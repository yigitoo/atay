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

```
📦ai (This folder for creating an ai application for ATAY System)
 ┣ 📂data
 ┃ ┗ 📜file.txt
 ┣ 📜model.py
 ┗ 📜__init__.py
📦Arduino (Arduino projects used in ATAY System)
 ┗ 📂ATAY
 ┃ ┣ 📂data (This folder is used for storing server data and website files)
 ┃ ┃ ┣ 📂addBuilding
 ┃ ┃ ┃ ┗ 📜index.html
 ┃ ┃ ┣ 📜anamenu.html
 ┃ ┃ ┣ 📜highcharts.js (library)
 ┃ ┃ ┣ 📜index.html
 ┃ ┃ ┣ 📜leaflet.js (library)
 ┃ ┃ ┣ 📜map.html
 ┃ ┗ 📜ATAY.ino (Arduino C++ code for individual microcontrollers in ATAY System)
📦server (Main server folder for backend of this project)
 ┣ 📂static
 ┃ ┗ 📜robots.txt
 ┣ 📜.env.local
 ┣ 📜database.py
 ┣ 📜Makefile
 ┣ 📜queries.sql (For creating database tables.)
 ┗ 📜requirements.txt
 📦website
 ┣ 📂public
 ┃ ┗ 📜vite.svg
 ┣ 📂src
 ┃ ┣ 📂assets
 ┃ ┃ ┗ 📜react.svg
 ┃ ┣ 📜App.css
 ┃ ┣ 📜App.jsx
 ┃ ┣ 📜index.css
 ┃ ┗ 📜main.jsx
 ┣ 📜.eslintrc.cjs
 ┣ 📜.gitignore
 ┣ 📜index.html
 ┣ 📜package-lock.json
 ┣ 📜package.json
 ┣ 📜README.md
 ┣ 📜vite.config.js
 ┗ 📜tailwind.config.js
📜.gitignore
📜README.md (This file)
```
<br>

# To see a detailed example DB Diagram of ATAY:
---

![ATAY Database Diagram](assets/atay_db_diagram.png)

_P.S: If you want to see exact database variable names. see the ```server/database.py```_

