#!/usr/bin/env python3
"""
embassy_poller.py — Substituto PULL do Embassy Dispatch (GitHub Actions)

Consulta a API REST do GitHub (chamadas de API não consomem minuto de
Actions, mesmo com billing/spending-limit zerado) por push/issue-fechada/
release novos em cada corpo listado no manifest do sub-plano D
(~/embassy/sheldon.json) e cria a mesma issue [embassy] no repo agregador
que o workflow reusável `embassy-dispatch.yml` criava.

Motivo: conta GitHub bloqueada por billing (Actions), 2026-08-24 — decisão
registrada em Amilcar-Constellation/adr/adr-016-embassy-poller-substitui-actions.md.

`embassy_sentinel.py` (mesma pasta) não muda — continua consumindo estas
issues [embassy] pra gerar o digest semanal e fechá-las.

Cron sugerido: */15 * * * *  no Oráculo-VPS (nexus-vps01).

Requisitos: Python >= 3.9, só biblioteca padrão (a issue é criada pela API
REST — não depende da CLI `gh`). PAT com permissão de escrever issues em
EMBASSY_REPO.

Garantias de falha (o poller NÃO falha em silêncio):
  - o estado de um evento só avança DEPOIS que a issue foi criada; se a
    criação falhar, o evento é tentado de novo na próxima rodada;
  - qualquer falha (token expirado/sem permissão, rede, repo do manifest)
    faz o processo sair com código 1 e fica registrada no heartbeat;
  - todo ciclo grava o heartbeat (EMBASSY_HEARTBEAT, padrão
    ~/embassy/heartbeat.json) com `status` ok|error — alerte se o `mtime`
    ou o campo `last_run` passar de ~48h.

Uso:
    EMBASSY_PAT=xxx python3 embassy_poller.py --check     # valida token, repo e manifest (sem criar issue)
    EMBASSY_PAT=xxx python3 embassy_poller.py --dry-run   # mostra o que despacharia
    EMBASSY_PAT=xxx python3 embassy_poller.py             # roda de verdade
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

API = os.environ.get("EMBASSY_API", "https://api.github.com").rstrip("/")
CONSTELLATION_REPO = os.environ.get("EMBASSY_REPO", "paulinett1508-dev/Amilcar-Constellation")
GH_TOKEN = os.environ.get("EMBASSY_PAT") or os.environ.get("GITHUB_TOKEN")
MANIFEST_PATH = os.path.expanduser(os.environ.get("EMBASSY_MANIFEST", "~/embassy/sheldon.json"))
STATE_PATH = os.path.expanduser(os.environ.get("EMBASSY_POLLER_STATE", "~/embassy/poller_state.json"))
HEARTBEAT_PATH = os.path.expanduser(os.environ.get("EMBASSY_HEARTBEAT", "~/embassy/heartbeat.json"))

# Mesma exclusão de ruído do embassy.yml original (paths-ignore) — evita
# disparar embassy por commit só de doc/config.
_NOISE_SUFFIXES = (".md", ".lock", ".log")
_NOISE_PREFIXES = (".github/", "docs/")


def _gh_api(path: str, method: str = "GET", payload: dict | None = None):
    data = json.dumps(payload).encode() if payload is not None else None
    headers = {
        "Authorization": f"Bearer {GH_TOKEN}",
        "Accept": "application/vnd.github+json",
        "User-Agent": "embassy-poller",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(f"{API}{path}", data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read().decode()
            return json.loads(body) if body else None
    except urllib.error.HTTPError as exc:
        if exc.code == 404 and method == "GET":
            return None
        detail = exc.read().decode(errors="replace")[:200]
        raise RuntimeError(f"HTTP {exc.code} em {method} {path}: {detail}") from exc


def _load_repos() -> list[str]:
    # Manifest ausente/vazio é erro de configuração, não "nada a fazer":
    # antes isso saía com código 0 e o poller ficava mudo sem ninguém notar.
    if not os.path.exists(MANIFEST_PATH):
        raise RuntimeError(f"manifest ausente: {MANIFEST_PATH}")
    with open(MANIFEST_PATH, encoding="utf-8") as f:
        manifest = json.load(f)
    repos = sorted({entry["repo"] for entry in manifest if entry.get("repo")})
    if not repos:
        raise RuntimeError(f"nenhum repo no manifest: {MANIFEST_PATH}")
    return repos


def _load_state() -> dict:
    # Estado corrompido derruba a rodada (erro alto) em vez de recomeçar do
    # zero: recomeçar regravaria o baseline e perderia eventos em silêncio.
    if os.path.exists(STATE_PATH):
        with open(STATE_PATH, encoding="utf-8") as f:
            return json.load(f)
    return {}


def _write_json_atomic(path: str, data: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def _save_state(state: dict) -> None:
    _write_json_atomic(STATE_PATH, state)


def _write_heartbeat(status: str, repos: int, failures: list[str]) -> None:
    _write_json_atomic(HEARTBEAT_PATH, {
        "last_run": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "status": status,
        "repos": repos,
        "failures": failures,
    })


def _corpo_name(repo: str) -> str:
    return repo.split("/", 1)[-1]


def _is_noise_path(path: str) -> bool:
    return path.endswith(_NOISE_SUFFIXES) or path.startswith(_NOISE_PREFIXES)


def _push_worth_dispatch(commit: dict) -> bool:
    files = commit.get("files")
    if not files:
        return True  # sem info de arquivo (ex.: merge commit grande) — não arrisca omitir
    return any(not _is_noise_path(f["filename"]) for f in files)


def _dispatch(dry_run: bool, corpo: str, resumo: str, tipo: str, origem_url: str, ator: str, data: str) -> None:
    """Cria a issue [embassy]. Levanta exceção se não conseguir — quem chama
    só avança o estado depois que esta função retorna sem erro."""
    title = f"[embassy] {corpo} — {resumo}"
    body = (
        f"**Corpo:** {corpo}\n"
        f"**Evento:** {tipo}\n"
        f"**Data:** {data or datetime.now(timezone.utc).isoformat(timespec='seconds')}\n"
        f"**Ator:** {ator}\n"
        f"**Origem:** {origem_url}\n\n"
        f"{resumo}"
    )
    if dry_run:
        print(f"[dry-run] criaria issue em {CONSTELLATION_REPO}: {title}")
        return
    created = _gh_api(
        f"/repos/{CONSTELLATION_REPO}/issues", method="POST",
        payload={"title": title, "body": body, "labels": ["embassy"]},
    )
    if not created or "number" not in created:
        raise RuntimeError(f"criação de issue em {CONSTELLATION_REPO} sem número na resposta")
    print(f"[embassy_poller] issue #{created['number']} criada: {title}")


def _poll_push(repo: str, state: dict, dry_run: bool) -> None:
    repo_state = state.setdefault(repo, {})
    default_branch = repo_state.get("default_branch")
    if not default_branch:
        meta = _gh_api(f"/repos/{repo}") or {}
        default_branch = meta.get("default_branch", "main")
        repo_state["default_branch"] = default_branch

    commit = _gh_api(f"/repos/{repo}/commits/{default_branch}")
    if not commit:
        return
    sha = commit["sha"]
    if repo_state.get("last_push_sha") == sha:
        return
    is_first_run = "last_push_sha" not in repo_state
    # Primeira rodada só grava baseline — não dispara o histórico inteiro.
    if not is_first_run and _push_worth_dispatch(commit):
        msg = commit["commit"]["message"].splitlines()[0]
        author = (commit.get("author") or {}).get("login") or commit["commit"]["author"]["name"]
        date = commit["commit"]["author"]["date"]
        resumo = f"push em `{default_branch}` — {msg} ({sha[:7]})"
        _dispatch(dry_run, _corpo_name(repo), resumo, "push", commit["html_url"], author, date)
    # Só chega aqui se não havia o que despachar ou se o despacho deu certo.
    repo_state["last_push_sha"] = sha


def _poll_closed_issues(repo: str, state: dict, dry_run: bool) -> None:
    repo_state = state.setdefault(repo, {})
    since = repo_state.get("last_issue_check")
    now_iso = datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
    if since is None:
        repo_state["last_issue_check"] = now_iso
        return  # baseline — não varre issues fechadas no passado

    issues = _gh_api(
        f"/repos/{repo}/issues?state=closed&since={since}&sort=updated&direction=asc&per_page=50"
    ) or []
    dispatched = repo_state.setdefault("dispatched_issue_keys", [])
    for issue in issues:
        if "pull_request" in issue:
            continue
        closed_at = issue.get("closed_at")
        if not closed_at or closed_at < since:
            continue
        key = f"{issue['number']}:{closed_at}"
        if key in dispatched:
            continue
        resumo = f"issue #{issue['number']} fechada — {issue['title']}"
        _dispatch(dry_run, _corpo_name(repo), resumo, "issue_closed",
                  issue["html_url"], (issue.get("user") or {}).get("login", "?"), closed_at)
        # Registra a chave logo após cada sucesso: se uma issue seguinte falhar,
        # esta não é recriada na rodada seguinte.
        dispatched.append(key)
    repo_state["dispatched_issue_keys"] = sorted(dispatched)[-200:]  # não crescer pra sempre
    # last_issue_check só avança se o laço terminou sem exceção.
    repo_state["last_issue_check"] = now_iso


def _poll_release(repo: str, state: dict, dry_run: bool) -> None:
    repo_state = state.setdefault(repo, {})
    release = _gh_api(f"/repos/{repo}/releases/latest")
    if not release:
        return
    tag = release["tag_name"]
    if repo_state.get("last_release_tag") == tag:
        return
    is_first_run = "last_release_tag" not in repo_state
    if not is_first_run:
        resumo = f"release `{tag}` publicado — {release.get('name') or tag}"
        _dispatch(dry_run, _corpo_name(repo), resumo, "release", release["html_url"],
                  (release.get("author") or {}).get("login", "?"), release.get("published_at", ""))
    repo_state["last_release_tag"] = tag


def _check(repos: list[str]) -> list[str]:
    """Valida o ambiente sem criar issue: token, acesso ao repo agregador e
    acesso a cada repo do manifest. Devolve a lista de problemas."""
    problems: list[str] = []
    try:
        me = _gh_api("/user")
        print(f"[check] token válido (usuário: {(me or {}).get('login', '?')})")
    except RuntimeError as exc:
        problems.append(f"token inválido ou expirado: {exc}")
    try:
        agg = _gh_api(f"/repos/{CONSTELLATION_REPO}")
        if agg is None:
            problems.append(f"repo agregador inacessível: {CONSTELLATION_REPO}")
        else:
            perms = agg.get("permissions")
            if perms is None:
                print(f"[check] aviso: API não informou permissões em {CONSTELLATION_REPO}")
            elif not (perms.get("push") or perms.get("triage") or perms.get("admin")):
                problems.append(f"token sem permissão de escrita em {CONSTELLATION_REPO}")
            else:
                print(f"[check] escrita em {CONSTELLATION_REPO}: ok")
    except RuntimeError as exc:
        problems.append(f"repo agregador: {exc}")
    for repo in repos:
        try:
            if _gh_api(f"/repos/{repo}") is None:
                problems.append(f"repo do manifest inacessível: {repo}")
            else:
                print(f"[check] {repo}: ok")
        except RuntimeError as exc:
            problems.append(f"{repo}: {exc}")
    return problems


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="imprime o que seria despachado, sem criar issues nem gravar estado")
    parser.add_argument("--check", action="store_true", help="valida token, repo agregador e manifest, sem criar issues nem gravar estado")
    args = parser.parse_args()
    read_only = args.dry_run or args.check

    failures: list[str] = []
    repos: list[str] = []

    if not GH_TOKEN:
        failures.append("EMBASSY_PAT/GITHUB_TOKEN ausente no ambiente")
    else:
        try:
            repos = _load_repos()
        except (RuntimeError, ValueError, OSError) as exc:
            failures.append(str(exc))

    if not failures and args.check:
        failures = _check(repos)
    elif not failures:
        try:
            state = _load_state()
        except (ValueError, OSError) as exc:
            failures.append(f"estado ilegível ({STATE_PATH}): {exc}")
            state = None
        for repo in repos if state is not None else []:
            try:
                _poll_push(repo, state, args.dry_run)
                _poll_closed_issues(repo, state, args.dry_run)
                _poll_release(repo, state, args.dry_run)
            except Exception as exc:  # um repo com problema não derruba os demais
                failures.append(f"{repo}: {exc}")
        if state is not None and not args.dry_run:
            _save_state(state)  # eventos que falharam NÃO avançaram o estado (ver _poll_*)

    for f in failures:
        print(f"[embassy_poller] FALHA: {f}", file=sys.stderr)
    if not read_only:
        _write_heartbeat("error" if failures else "ok", len(repos), failures)
    elif args.dry_run:
        print("[dry-run] estado não persistido")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
