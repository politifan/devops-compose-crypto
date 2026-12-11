# Домашнее задание по DevOps · Ethereum

Николай, настрой сервисы вручную по PDF с заданием. Python-приложение уже написано. По кнопке оно читает номер последнего блока Ethereum через публичный RPC PublicNode. Для проверки без сети можно записать `rpc_url = ""` в `config.toml`.

Браузер → опубликованный порт хоста → Nginx (8080) → app (8000) → Ethereum RPC (HTTPS 443).

Учебная копия находится в `~/devops-compose-labs/devops-compose-crypto`. Собери свой Compose и свой конфиг Nginx в отдельном каталоге `~/nikolai-crypto`, на порту 18181. Готовые конфиги в репозитории используются серверным демо.

## Демо

```sh
ssh -N -L 18081:127.0.0.1:18081 nikolai@quark-new
```

Открой http://127.0.0.1:18081 и нажми «Получить номер блока».

[Шпаргалка Compose](CHEATSHEET.md) · [Ethereum RPC PublicNode](https://ethereum.publicnode.com/)
