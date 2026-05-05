##LLM Consultation System (Auth + Bot Services)
##Overview

This project implements a distributed LLM-based consultation system built with a microservice architecture.

It consists of two independent services:

Auth Service — handles user registration, authentication, and JWT issuing
Bot Service — processes Telegram messages, validates JWT, and interacts with LLM asynchronously

The system follows strict separation of concerns and communicates using JWT tokens and message queues.

##Architecture
[ User ]
   ↓
[ Telegram Bot ]
   ↓
[ Bot Service ] ---> [ RabbitMQ ] ---> [ Celery Worker ] ---> [ OpenRouter LLM ]
        ↓
     [ Redis ]
        ↓
[ Auth Service ] (JWT validation only)
##Key Principles
Services are fully independent
Auth Service is the only component issuing JWT
Bot Service only validates JWT
No shared database between services
Asynchronous processing via Celery + RabbitMQ
##Auth Service

##Responsibilities
User registration
Password hashing
Login & JWT issuing
User validation

##Endpoints
POST /auth/register
POST /auth/login

##JWT Payload
sub — user ID
role
iat — issued at
exp — expiration

##Bot Service

##Responsibilities
Telegram bot interaction
JWT validation
Sending tasks to queue
Returning LLM responses

##Key Features
Does NOT store users
Does NOT issue JWT
Uses Redis for:
session binding (telegram_id → JWT)
Sends LLM requests via Celery

##Async Processing

##Stack
RabbitMQ — message broker
Celery — background workers
Redis — result backend & state storage

##Flow
User sends message to bot
Bot Service creates Celery task
Worker processes request
Worker calls LLM (OpenRouter)
Response is sent back to user

##Getting Started
1. Run all services (recommended)
docker-compose up --build
2. Manual startup (dev mode)
Auth Service
cd auth_service
uv run uvicorn app.main:app --reload
Bot Service
cd bot_service
uv run python -m app.bot.dispatcher
Celery Worker
uv run celery -A app.infra.celery_app worker --loglevel=info
##Environment Variables

Example .env:

OPENROUTER_API_KEY=...
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_MODEL=openai/gpt-3.5-turbo

TELEGRAM_BOT_TOKEN=...
BOT_TOKEN=...

JWT_SECRET=...
JWT_ALG=HS256

REDIS_URL=redis://redis:6379/0
RABBITMQ_URL=amqp://guest:guest@rabbitmq:5672//

##Testing
##Stack
pytest
fakeredis
respx
##Run tests
export PYTHONPATH=$(pwd)
pytest

Tests include:

Unit tests (Auth & Bot logic)
Integration tests (Auth endpoints)

![Test1](images/Test1.png)

##Important Notice (Telegram & LLM Access)

This project may not work without VPN in some regions.

Possible issues:
Telegram API blocked (api.telegram.org)
OpenRouter / OpenAI → 403 Forbidden
SSL / connection errors
Solution:

Use VPN (EU / US region recommended)

##Validation Rules

Emails must follow:

surname@email.com

##Screenshots

## Auth Service - Registration

![Registration](images/Registration.png)

## Auth Service - Login

![Login](images/Login.png)

## Result

![Result](images/reg+auth.png)

## RabbitMQ

![Rabbit](images/Rabbit.png)

![Rabbit](images/Rabbit1.png)

![Rabbit Worked!](images/Rabbit3.png)

## Telegram - Bot

![Bot](images/Bot.png)

![Bot](images/bot1.png)

![Bot](images/bot2.png)


Summary
Fully asynchronous LLM pipeline
Clean microservice separation
JWT-based authentication
Scalable architecture with queues
Quick Start (TL;DR)
docker-compose up --build

Then open Telegram and start chatting with your bot

