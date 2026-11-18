---
name: express-best-practices
description: "Express Best Practices — Configurar aplicacoes Express com seguranca, organizacao e tratamento de erros correto desde o inicio."
---

<!-- agnostic-core:generated — não editar; a fonte é .agnostic-core/skills/ -->

Express Best Practices

Objetivo: Configurar aplicacoes Express com seguranca, organizacao e tratamento de erros correto desde o inicio.

Ver `skills/backend/error-handling.md` para o conceito agnostico de classificacao de
erros (operacional vs. programacao) e o que logar vs. expor — aqui vai a implementacao
concreta em Node/Express.

---

TRATAMENTO DE ERROS

  class AppError extends Error {
    constructor(message, statusCode = 500, code = 'INTERNAL_ERROR') {
      super(message)
      this.name = 'AppError'
      this.statusCode = statusCode
      this.code = code
      this.isOperational = true // distingue de erros de programacao
    }
  }

  class NotFoundError extends AppError {
    constructor(resource = 'Recurso') {
      super(`${resource} nao encontrado`, 404, 'NOT_FOUND')
    }
  }

  class ValidationError extends AppError {
    constructor(message, details = []) {
      super(message, 422, 'VALIDATION_ERROR')
      this.details = details
    }
  }

  class UnauthorizedError extends AppError {
    constructor(message = 'Nao autorizado') {
      super(message, 401, 'UNAUTHORIZED')
    }
  }

  class ConflictError extends AppError {
    constructor(message) {
      super(message, 409, 'CONFLICT')
    }
  }

  // middleware/errorHandler.js
  const errorHandler = (err, req, res, next) => {
    const requestId = req.headers['x-request-id'] || 'sem-id'

    if (err.isOperational) {
      logger.warn({ requestId, code: err.code, message: err.message })
      return res.status(err.statusCode).json({
        error: {
          code: err.code,
          message: err.message,
          ...(err.details && { details: err.details })
        }
      })
    }

    logger.error({ requestId, err }, 'Erro nao tratado')
    return res.status(500).json({
      error: {
        code: 'INTERNAL_ERROR',
        message: 'Erro interno. Tente novamente em alguns instantes.'
      }
    })
  }

  // app.js — SEMPRE o ultimo middleware
  app.use(errorHandler)

Async/await sem wrapper — erro nao chega ao errorHandler:
  // RUIM
  app.get('/users/:id', async (req, res) => {
    const user = await User.findById(req.params.id) // pode lancar, nao tratado
    res.json(user)
  })

Com wrapper ou express-async-errors:
  // BOM — opcao 1: try/catch explicito
  app.get('/users/:id', async (req, res, next) => {
    try {
      const user = await User.findById(req.params.id)
      if (!user) throw new NotFoundError('Usuario')
      res.json(user)
    } catch (err) {
      next(err)
    }
  })

  // BOM — opcao 2: instalar express-async-errors (propaga automaticamente)
  require('express-async-errors')

  app.get('/users/:id', async (req, res) => {
    const user = await User.findById(req.params.id)
    if (!user) throw new NotFoundError('Usuario')
    res.json(user)
  })

Mapeamento de erros de integracao:
  // Banco de dados
  try {
    await db.query(...)
  } catch (err) {
    if (err.code === '23505') throw new ConflictError('Email ja cadastrado') // PostgreSQL unique violation
    if (err.code === 11000) throw new ConflictError('Email ja cadastrado')  // MongoDB duplicate key
    throw err // propaga erros inesperados
  }

  // APIs externas
  try {
    const res = await axios.post(url, data, { timeout: 5000 })
    return res.data
  } catch (err) {
    if (err.code === 'ECONNABORTED') throw new AppError('Servico externo indisponivel', 503, 'EXTERNAL_TIMEOUT')
    if (err.response?.status === 429) throw new AppError('Limite de requisicoes atingido', 429, 'RATE_LIMITED')
    throw new AppError('Erro ao comunicar com servico externo', 502, 'EXTERNAL_ERROR')
  }

Regras:
- [ ] errorHandler e sempre o ULTIMO app.use()
- [ ] Nunca expor stack trace, mensagens de banco ou paths internos ao cliente
- [ ] Sempre incluir requestId no log para rastreabilidade
- [ ] Resposta de erro segue estrutura padrao (ver rest-api-design.md)

---

ORDEM DE MIDDLEWARES

A ordem importa — um middleware incorreto pode anular o seguinte:

  const express = require('express')
  const helmet = require('helmet')
  const cors = require('cors')
  const rateLimit = require('express-rate-limit')
  const morgan = require('morgan')
  require('express-async-errors')  // propagar erros async automaticamente

  const app = express()

  // 1. Seguranca (primeiro — antes de qualquer parse de body)
  app.use(helmet())
  app.use(cors(corsOptions))

  // 2. Rate limiting (antes de processar a request)
  app.use('/auth', authLimiter)
  app.use(globalLimiter)

  // 3. Logging de requests
  app.use(morgan('combined'))

  // 4. Parse de body
  app.use(express.json({ limit: '1mb' }))
  app.use(express.urlencoded({ extended: true, limit: '1mb' }))

  // 5. Rotas
  app.use('/v1/auth', authRoutes)
  app.use('/v1/users', authenticate, userRoutes)
  app.use('/v1/tasks', authenticate, taskRoutes)

  // 6. 404 handler (antes do error handler)
  app.use((req, res) => {
    res.status(404).json({ error: { code: 'NOT_FOUND', message: 'Rota nao encontrada' } })
  })

  // 7. Error handler (ULTIMO — com 4 parametros)
  app.use(errorHandler)

---

HELMET — SEGURANCA DE HEADERS

  app.use(helmet({
    contentSecurityPolicy: {
      directives: {
        defaultSrc: ["'self'"],
        scriptSrc: ["'self'"],
        styleSrc: ["'self'", "'unsafe-inline'"],
        imgSrc: ["'self'", 'data:', 'https:'],
      },
    },
    hsts: { maxAge: 31536000, includeSubDomains: true },
  }))

Headers que o Helmet configura automaticamente:
- X-Content-Type-Options: nosniff
- X-Frame-Options: SAMEORIGIN
- X-XSS-Protection: 0 (moderno — desativa handler antigo)
- Referrer-Policy: no-referrer
- Remove X-Powered-By

---

CORS

  const corsOptions = {
    origin: (origin, callback) => {
      const allowed = process.env.ALLOWED_ORIGINS?.split(',') || []
      if (!origin || allowed.includes(origin)) {
        callback(null, true)
      } else {
        callback(new Error('Origem nao permitida pelo CORS'))
      }
    },
    methods: ['GET', 'POST', 'PUT', 'PATCH', 'DELETE'],
    allowedHeaders: ['Content-Type', 'Authorization', 'X-Request-ID'],
    credentials: true,
    maxAge: 86400, // cache preflight por 24h
  }

Regras:
- [ ] Nunca usar `origin: '*'` com `credentials: true` (erro de CORS)
- [ ] Lista de origens permitidas via variavel de ambiente, nunca hardcoded
- [ ] Em desenvolvimento: `origin: true` apenas com NODE_ENV=development

---

RATE LIMITING

  const { rateLimit } = require('express-rate-limit')

  // Limite global (todas as rotas)
  const globalLimiter = rateLimit({
    windowMs: 15 * 60 * 1000, // 15 minutos
    max: 100,                  // 100 requests por IP por janela
    standardHeaders: true,
    legacyHeaders: false,
    message: { error: { code: 'TOO_MANY_REQUESTS', message: 'Limite de requisicoes atingido.' } }
  })

  // Limite estrito para autenticacao
  const authLimiter = rateLimit({
    windowMs: 15 * 60 * 1000,
    max: 5,                    // 5 tentativas de login por IP
    skipSuccessfulRequests: true, // nao contar requests com sucesso
  })

---

ORGANIZACAO DE ROTAS

  // routes/userRoutes.js — apenas roteamento
  const router = require('express').Router()
  const userController = require('../controllers/userController')
  const { validateUpdateUser } = require('../middleware/validators')

  router.get('/', userController.listUsers)
  router.get('/:id', userController.getUser)
  router.put('/:id', validateUpdateUser, userController.updateUser)
  router.delete('/:id', userController.deleteUser)

  module.exports = router

  // controllers/userController.js — orquestra, delega para service
  const userService = require('../services/userService')

  exports.getUser = async (req, res) => {
    const user = await userService.findById(req.params.id)
    res.json(user)
  }

  exports.updateUser = async (req, res) => {
    const user = await userService.update(req.params.id, req.body)
    res.json(user)
  }

Regras:
- [ ] Controller nao tem logica de negocio — apenas orquestra
- [ ] Service nao conhece req/res — recebe dados puros, retorna dados puros
- [ ] Validacao de input em middleware dedicado (nao no controller)

---

VALIDACAO DE INPUT

  // middleware/validators.js usando Zod
  const { z } = require('zod')

  const updateUserSchema = z.object({
    name: z.string().min(2).max(100).optional(),
    email: z.string().email().optional(),
  }).strict() // rejeita campos extras

  exports.validateUpdateUser = (req, res, next) => {
    const result = updateUserSchema.safeParse(req.body)
    if (!result.success) {
      const details = result.error.issues.map(i => ({
        field: i.path.join('.'),
        message: i.message
      }))
      return next(new ValidationError('Dados invalidos', details))
    }
    req.body = result.data // sobrescreve com dado sanitizado
    next()
  }

---

REQUEST ID PARA RASTREABILIDADE

  const { v4: uuidv4 } = require('uuid')

  app.use((req, res, next) => {
    req.requestId = req.headers['x-request-id'] || uuidv4()
    res.set('X-Request-ID', req.requestId)
    next()
  })

  // Usar no logger e no error handler
  logger.info({ requestId: req.requestId, method: req.method, url: req.url })

---

CHECKLIST

- [ ] Ordem de middlewares: helmet → cors → rate-limit → body-parser → rotas → 404 → errorHandler
- [ ] helmet() configurado (nao apenas `app.use(helmet())` default em producao)
- [ ] CORS com lista de origens explicita, nao `origin: '*'`
- [ ] Rate limiting em rotas de autenticacao e globalmente
- [ ] express-async-errors instalado ou try/catch em todos os controllers async
- [ ] Validacao de input com schema (Zod, Joi, Yup) antes de processar
- [ ] X-Request-ID propagado nos logs e na resposta
- [ ] Limite de tamanho de body configurado (padrao 100kb e pequeno demais para uploads)
