# Prosty system przesyłu danych poprzez wifi
oraz ich wyświetlania w oparciu o biblioteki ZeroMQ oraz serwer flask. Składa się z dwóch części: ground station (odbiornik), oraz plane (nadajnik)

## Plane
Nadajnik składa się z pliku main, oraz klasy obsługującej połączenie CommsClient. Do przesyłania danych używana jest biblioteka ZeroMQ,
ze względu na jej prostotę działania, oraz odporność na zakłócenia / przerwy w połączeniu. 

Każdy komunikat jest wysyłany jako pakiet wieloelementowy, gdzie pierwszym elementem zawsze jest JSON informujący odbiorcę, 
jakiego formatu dane będą przesłane następnie.
Plik main zawiera prostą aplikację konsolową pozwalającą na testowanie systemu.

## Ground Station
Odbiornik zawiera pliki main (odpowiedzialny za tworzenie serwera wyświetlającego odebrane informację) i CommsServer (odpowiedzialny za zarządzanie logiką połączenia).

Serwer zawiera endpointy:
```
/
```
Wyświetlający wszystkie odebrane zdjęcia
```
/images/<filename>
```
Wyświetlający wybrane zdjęcie
```
/messages
```
Wyświetlający odebrane wiadomości

##
Do wykonania zadania założono, że zarówno odbiornik jak i nadajnik mają ustawiony statycznie znany wcześniej adres IP.
