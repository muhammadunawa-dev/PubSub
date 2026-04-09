# PubSub
# MQTT Monitoring System (Publish–Subscribe Architecture)

## Deskripsi

Aplikasi ini merupakan implementasi komunikasi publish–subscribe menggunakan protokol MQTT dengan broker Mosquitto dan library Paho-MQTT Python.

Aplikasi terdiri dari:

2 Publisher
2 Subscriber
1 Broker
3 Topic komunikasi

## Arsitektur Sistem

Publisher CPU → Broker Mosquitto → Subscriber Monitor
Publisher RAM → Broker Mosquitto → Subscriber Alert

## Topik yang Digunakan

server/cpu
server/ram
server/status

## Teknologi

Python
Mosquitto MQTT Broker
Paho-MQTT Library

## Cara Menjalankan

Install dependency:

pip install paho-mqtt psutil

Run subscriber:

python subscriber_monitor.py
python subscriber_alert.py

Run publisher:

python publisher_cpu.py
python publisher_ram.py

## Hasil

Subscriber berhasil menerima pesan dari publisher melalui broker sesuai topik masing-masing secara realtime.

