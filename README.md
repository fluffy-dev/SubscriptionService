# Subscription Payment Service

## Архитектура

Проект реализован на FastAPI с использованием clean architecture и layered подхода.
Основные слои: **Router → Service → Repository → Model**.
Зависимости инжектируются через FastAPI `Depends()` с типизированными алиасами (`Annotated[Class, Depends()]`).
Бизнес-логика находится в сервисном слое, доступ к базе данных — только через репозитории.
Внешнее взаимодействие с платёжными провайдерами изолировано в `PaymentGateway`.

## Добавление нового платёжного провайдера

1. Добавьте имя провайдера в переменную окружения `AVAILABLE_PAYMENT_PROVIDERS` (через запятую).
2. При необходимости кастомной логики — расширьте класс `PaymentGateway` в `src/payment/service/gateway.py`.
3. Основная бизнес-логика (`PaymentService`) и API не требуют изменений.

## Запуск проекта

1. Скопируйте `.env.example` в `.env` и настройте переменные.
2. Запустите через Docker Compose: `docker compose up --build`.
3. API будет доступен на `http://localhost:8000`, Swagger-документация — на `http://localhost:8000/docs`.
