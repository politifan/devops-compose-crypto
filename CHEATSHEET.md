# Шпаргалка Docker Compose

Команды выполняются из каталога проекта. Для отдельной копии передавайте один и тот же `-p ИМЯ` во всех командах.

| Команда | Когда применять |
|---|---|
| `docker compose config --quiet` | Проверить YAML, подстановки и обязательные переменные |
| `docker compose config --services` | Узнать имена сервисов. Полный `config` может раскрыть секреты |
| `docker compose up -d --build --wait` | Собрать, применить конфиг и дождаться готовности |
| `docker compose ps -a` | Увидеть остановленные контейнеры, healthcheck и порты |
| `docker compose logs --tail=80 app proxy` | Сверить логи приложения и прокси. Для БД заменить список на `db` |
| `docker compose logs -f app` | Смотреть поток логов |
| `docker compose exec proxy nginx -t` | Проверить синтаксис Nginx в работающем контейнере |
| `docker compose exec proxy wget -S -O- http://app:8000/health` | Проверить DNS сети Compose и обход reverse proxy |
| `docker compose port proxy 8080` | Узнать опубликованный порт |
| `docker compose restart app` | Перезапустить текущий контейнер, перечитать смонтированный конфиг |
| `docker compose up -d --force-recreate --wait app` | Пересоздать контейнер и гарантированно подхватить конфиг/окружение |
| `docker compose stop` / `docker compose start` | Остановить и поднять те же контейнеры |
| `docker compose down` | Удалить контейнеры и сети, сохранив именованные тома |
| `docker volume ls` | Найти том проекта, затем посмотреть его через `docker volume inspect ИМЯ` |

`.env` даёт значения для подстановки в Compose. В контейнер они попадают через `environment` или `env_file`. Правки `.env` применяй через `up -d`; `restart` использует окружение уже созданного контейнера. В healthcheck с `CMD-SHELL` запись `$` (два обычных доллара) откладывает подстановку до запуска команды внутри контейнера.

[Сети Compose](https://docs.docker.com/compose/how-tos/networking/) · [Порядок запуска](https://docs.docker.com/compose/how-tos/startup-order/) · [Удаление ресурсов](https://docs.docker.com/reference/cli/docker/compose/down/)
