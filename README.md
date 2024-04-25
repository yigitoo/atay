# ATAY: Ağ Tabanlı Afet Yönetim Sistemi

## !!! documentation process are not completed and the project is in-development !!!

## Definitions:

- ATAY: Ağ Tabanlı Afet Yönetim(i)
- NBDM: Network Based Disaster Management (ATAY in English)
- Geolocation API
- API key: An Application Programming Interface authentication
key for using the Geolocation Services.

<br>

---

Please run the following command before using scripts.

```bash
$ chmod u+x ./scripts/*.sh
```

And please create .env.local file like this:
```bash
#DB_CREDENTIALS
HOST=localhost
PORT=3306
USERNAME=root
PASSWORD=yourpassword
DRIVER=pymysql
DIALECT=mysql
DB_NAME=atay
USERS_TABLE=users
STRUCTURES_TABLE=structures
CARD_DATASETS_TABLE=card_datasets
CARD_STATUSES_TABLE=card_statuses
SECRET_KEY=e58c587c-7c6d-415a-805b-fbabbc264308 # you can create it with uuid.uuid4()

```

## Folder structures
---

```markdown
 .
├──  ai
│  ├──  __init__.py
│  ├──  data_fetcher.py
│  └──  model.py
├──  assets
│  └──  atay_db_diagram.png
├──  atay-embedded
│  └──  test.py
├──  scripts
│  ├──  curl_request_generator.py
│  ├──  schema.sql
│  ├──  setup_db.bat
│  └──  setup_db.sh
├──  server
│  ├──  __pycache__
│  │  ├──  database.cpython-311.pyc
│  │  ├──  mylogger.cpython-311.pyc
│  │  ├──  responses.cpython-311.pyc
│  │  └──  utils.cpython-311.pyc
│  ├──  config
│  │  ├──  1-stderr-file.json
│  │  ├──  1-stderr-file.yaml
│  │  ├──  2-stderr-json-file.json
│  │  └──  2-stderr-json-file.yaml
│  ├──  logs
│  │  └──  atay.log
│  ├──  static
│  │  ├──  ATAY.png
│  │  ├──  favicon.ico
│  │  └── 󰚩 robots.txt
│  ├──  .env.local
│  ├──  .gitignore
│  ├──  database.py
│  ├──  Makefile
│  ├──  mylogger.py
│  ├──  requirements.txt
│  ├──  responses.py
│  ├──  server.py
│  └──  utils.py
├──  README.md
└──  TODO.md
[yigit@excaliburg870
```
<br>

# To see a detailed example DB Diagram of ATAY:
---

![ATAY Database Diagram](assets/atay_db_diagram.png)

_P.S: If you want to see exact database variable names. see the ```server/database.py```_

