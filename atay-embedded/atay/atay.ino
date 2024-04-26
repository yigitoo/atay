#include "SPIFFS.h"
#include "FS.h"

#include "Vector.h"

#include <WiFi.h>
#include <HTTPClient.h>


const char* ssid = "WIFI_SSID";
const char* password = "WIFI_PASSWORD";

void setup() {
  Serial.begin(9600);
  Vector<String> _data;
  
  if (SPIFFS.begin()) {
    if (SPIFFS.exists("/token.txt", "r")) {
      File file = SPIFFS.open("/token.txt", "r");
      
      while(file.available()) {
        _data.push_back(file.readStringUntil('\n'));
      }
      file.close();
    } else {
      Serial.println("TOKEN.TXT FILE DOES NOT EXIST.");
    }
  } else {
    Serial.println("SPIFFS not mounted.");
  }


  String serverName = "";

}

void loop() {


}
