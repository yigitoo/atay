# ATAY: Ağ Tabanlı Afet Yönetim Sistemi
---

## Definitions:
---

* ATAY: Ağ Tabanlı Afet Yönetim(i)

* NBDM: Network Based Disaster Management (ATAY in English)

* Geolocation API

* API key: An Application Programming Interface authentication
key for using the Geolocation Services.

<br>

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
 ┣ 📂model (DB Models)
 ┃ ┣ 📜struct.py (Building's information model for Database)
 ┃ ┗ 📜user.py (Administration user model for Database)
 ┣ 📜config.py
 ┣ 📜database.py
 ┣ 📜map.py
 ┣ 📜wsgi.py
 ┗ 📜__init__.py
📜.gitignore
📜README.md (This file)
📜.env(.local) (private environment variables stored in project)
```

<br>

