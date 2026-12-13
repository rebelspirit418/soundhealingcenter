# SONIC//NET — мировая карта саунд-хилинг центров

Тёмная «шпионская» интерактивная карта центров, школ, практиков и ассоциаций звукотерапии по всему миру.

**Скачать:** `SonicNet.exe` во вкладке [Releases](../../releases). Один файл 6.8 МБ, установка не нужна. Открывается окном Edge/Chrome; если окна закрыть, программа сама завершится примерно через 30 секунд.

## Что внутри
- **192 проверенные записи** в 30 странах, у 123 указан директор или основатель. У каждой записи есть ссылка на открытый источник (`data/records.py`). Координаты на уровне города.
- **Автоскан OpenStreetMap.** При первом запуске с интернетом карта сама ищет в OSM все подходящие объекты по миру (sound healing, gong bath, singing bowl, Klangtherapie, звукотерапия, lydbad, ljudbad, äänimalja, sonoterapia, klankschaal и др.) и добавляет их ромбами с точными координатами. Скан занимает 1–3 минуты, повторяется раз в 14 дней, его можно запустить кнопкой.
- Зум от всего мира до уровня улиц, тёмная карта, спутник или офлайн-контуры.
- Цвета по типу: центр, школа, практик, ассоциация. Типы включаются и выключаются, есть фильтр по стране, поиск и фильтр «только с директором».
- 5 цветовых тем интерфейса, CRT-эффект, сетка, кластеры или все точки.
- Досье по клику, скрытие точек, импорт CSV/JSON (можно перетащить на карту), экспорт в CSV.

## Сборка
```
npm i leaflet@1.9.4 leaflet.markercluster@1.5.3 world-atlas@2 topojson-client@3
pip install geonamescache
python data/build_data.py          # records.py -> centers.json / centers.csv
python web/build_html.py node_modules   # -> app/index.html (single file)
cd app && GOOS=windows GOARCH=amd64 go build -ldflags "-s -w -H windowsgui" -o ../dist/SonicNet.exe .
```
`app/index.html` можно открыть и просто в браузере.

Данные карты: © OpenStreetMap contributors (ODbL), © CARTO, Esri, Natural Earth.
