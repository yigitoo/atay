#include "SPIFFS.h"
#include "FS.h"

#include "lsm6dsm.h"

#include <WiFi.h>
#include <HTTPClient.h>
#include <Arduino_JSON.h>

LSM6DSM imu;

const char* ssid = "WIFI_SSID";
const char* password = "WIFI_PASSWORD";

unsigned long lastTime = 0;
unsigned long timerDelay = 5000;

String struct_id = "1";
String card_id = "1";

const char* hostFinderServer = "https://atay-host-url.vercel.app/";
String cardDataServer = "";

String httpGETRequest(const char* serverName) {
  WiFiClient client;
  HTTPClient http;
    
  // Your Domain name with URL path or IP address with path
  http.begin(client, serverName);
  
  // If you need Node-RED/server authentication, insert user and password below
  //http.setAuthorization("REPLACE_WITH_SERVER_USERNAME", "REPLACE_WITH_SERVER_PASSWORD");
  
  // Send HTTP POST request
  int httpResponseCode = http.GET();
  
  String payload = "{}"; 
  
  if (httpResponseCode>0) {
    Serial.print("HTTP Response code: ");
    Serial.println(httpResponseCode);
    payload = http.getString();
  }
  else {
    Serial.print("Error code: ");
    Serial.println(httpResponseCode);
  }
  // Free resources
  http.end();

  return payload;
}

String getCardDataServer() {
  const char* cardDataServer_json = httpGETRequest(hostFinderServer).c_str();
  JSONVar response = JSON.parse(cardDataServer_json);
  
  // JSON.typeof(jsonVar) can be used to get the type of the var
  if (JSON.typeof(response) == "undefined") {
    for(;;){Serial.println("Parsing input failed!");}
  }

  JSONVar keys = response.keys();
  JSONVar value = response[keys[0]];
  return JSON.stringify(value);
}

String getGyro() {
  return String(imu.readFloatGyroX()) + ";" + String(imu.readFloatGyroY()) + ";" + String(imu.readFloatGyroZ());
}

String getAccel() {
  return String(imu.readFloatAccelX()) + ";" + String(imu.readFloatAccelY()) + ";" + String(imu.readFloatAccelZ());
}

void setup() {
  Serial.begin(9600);
  String token;
  
  WiFi.begin(ssid, password);
  Serial.println("Connecting");
  while(WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }

  if(WiFi.status() == WL_CONNECTED) {
    cardDataServer = getCardDataServer();
  } else {
    for(;;){Serial.println("Cannot fetch the CardDataServer");}
  }
  

  if (SPIFFS.begin()) {
    if (SPIFFS.exists("/token.txt")) {
      File file = SPIFFS.open("/token.txt", "r");
      
      token = file.readString();
      
      file.close();
      
    } else {
      Serial.println("TOKEN.TXT FILE DOES NOT EXIST.");
    }
  } else {
    Serial.println("SPIFFS not mounted.");
  }
}

void loop() {
  //Send an HTTP POST request every 10 minutes
  if ((millis() - lastTime) > timerDelay) {
    //Check WiFi connection status
    if(WiFi.status()== WL_CONNECTED){
      WiFiClient client;
      HTTPClient http;
    
      // Your Domain name with URL path or IP address with path
      http.begin(client, cardDataServer + "addCardData");
      
      // If you need Node-RED/server authentication, insert user and password below
      //http.setAuthorization("REPLACE_WITH_SERVER_USERNAME", "REPLACE_WITH_SERVER_PASSWORD");
      
      // Specify content-type header
      http.addHeader("Content-Type", "application/json");
      // Data to send with HTTP POST
      String httpRequestData = String("{\"struct_id\": \"" + struct_id + ", \"card_id\": \"" + card_id + "\", \"gyro\": \"") + getGyro() + "\", \"accel\": \"" + getAccel() + "\"}";           
      // Send HTTP POST request
      int httpResponseCode = http.POST(httpRequestData);
      
      // If you need an HTTP request with a content type: application/json, use the following:
      //http.addHeader("Content-Type", "application/json");
      //int httpResponseCode = http.POST("{\"api_key\":\"tPmAT5Ab3j7F9\",\"sensor\":\"BME280\",\"value1\":\"24.25\",\"value2\":\"49.54\",\"value3\":\"1005.14\"}");

      // If you need an HTTP request with a content type: text/plain
      //http.addHeader("Content-Type", "text/plain");
      //int httpResponseCode = http.POST("Hello, World!");
     
      Serial.print("HTTP Response code: ");
      Serial.println(httpResponseCode);
        
      // Free resources
      http.end();
    }
    else {
      Serial.println("WiFi Disconnected");
    }
    lastTime = millis();
  }
}
