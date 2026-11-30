---
title: "SDK Development Guide > Recording Location"
id: 360037753291
url: https://support.countly.com/hc/en-us/articles/360037753291-SDK-Development-Guide
section: "Advanced"
edited_at: 2026-11-30T13:40:31Z
page: ../sdk-development-guide.md
---

## Recording Location

### Exposed Methods

**Config Methods**

```text
CountlyConfig.setLocation(countryCode, city, gpsCoordinates, ipAddress)
CountlyConfig.disableLocation()
```

**Instance Methods**

```text
CountlyInstance.setLocation(countryCode, city, gpsCoordinates, ipAddress)
CountlyInstance.disableLocation()
```

### Implementation Details

For config method **setLocation**:

```text
CountlyConfig.setLocation(countryCode, city, gpsCoordinates, ipAddress)
```

**Valid values:** The same as for the instance method setLocation.

**Logic:** Gives the location values to use from init on.

- The SDK keeps them in memory and uses them only while "location" consent is given: at init if consent is given then, otherwise as soon as it is given (see Consent). Without consent they are never sent
- When used, they are handled like an instance setLocation call: they go with the next begin_session, or in a separate location request when no begin_session will be sent (see Sending Location)
- Ignored when disableLocation is also set in the config
- Warns if city and country code are not given together

For config method **disableLocation**:

```text
CountlyConfig.disableLocation()
```

**Logic:** Starts the SDK with location turned off, as if the instance method disableLocation were called during init.

- Takes precedence over location values given in the config
- Applies whether or not "location" consent is given
- An instance setLocation call with at least one value turns location back on
- The server's "lt" setting takes precedence over it while the SDK Behavior Settings contain that key (see Server Setting)

For instance method **setLocation**:

```text
CountlyInstance.setLocation(countryCode, city, gpsCoordinates, ipAddress)
```

**Valid values**

- All four are nullable. Null or empty means "not given". At least one value should be given.
- countryCode: ISO 3166-1 alpha-2 code in uppercase, for example "US" or "DE"
- city: city name, for example "Berlin"
- gpsCoordinates: latitude and longitude in decimal degrees, separated by a comma, for example "52.52001,13.40495"
- ipAddress: an IPv4 or IPv6 address, for example "203.0.113.7"
- Values that don't fit these forms are logged as a warning and not used.

**Logic:** Replaces the stored location values with the given ones. A value that is not given clears the stored one.

- Ignored with a log while the server's "Allow Location Tracking" setting is off (see Server Setting)
- A call with at least one value turns location back on, if the app turned it off with disableLocation
- A call without any value only clears the stored values. To stop location tracking, the app calls disableLocation
- Warns if city and country code are not given together: the server can place a city only together with its country
- The values are sent as described in Sending Location: with the next begin_session if one is still to come, otherwise in a separate location request right away

For instance method **disableLocation**:

```text
CountlyInstance.disableLocation()
```

**Logic:** Turns location off until setLocation is called with a value.

- Applies whether or not "location" consent is given, so that a later consent does not turn location back on
- Clears all stored location values (country code, city, coordinates and IP address)
- Sends a location erase request (location=) right away, and every following begin_session carries location= as well (see Sending Location)
- While the server's SDK Behavior Settings contain "lt", the server's value takes precedence (see Server Setting). With "lt" true, location stays on and no erase request is sent; the stored values are still cleared. The app's choice is kept and applies once the settings no longer contain "lt"
- The off state is kept in memory only. After a restart, the app calls it again, or uses the config method

### General Information

SDKs should be able to send location information to the server. This information can include:

- Country code
- City name
- Latitude and longitude values
- IP address

- [Product Product](https://support.countly.com/hc/en-us/articles/4431589003545#h_01HAWAJ8QP38V2Q54RKAG9WRHN)
- [Other Uses](https://support.countly.com/hc/en-us/articles/4404570865433#h_01HCD3STXGT4RFT3MM4PF3XCCN)
- [Server Logic](https://support.countly.com/hc/en-us/articles/4403281285913#h_01HBPA9VW7HRTFJSMHZBA0X9X4)

What the server does with these values:

- **Country code and city** - stored on the user's profile as the user's country and city, from any request that carries them.
- **Coordinates** - stored on the profile; the server also works out the country and city from them, where those are not given.
- **IP address** - used only with a **begin_session** request that carries no other location values, to work out the country and city. Without it, the server uses the IP address the request came from. Giving an IP address is useful when requests do not come from the user's own device, for example through a proxy or from a backend.
- **Nothing** - a **begin_session** request without any location parameter lets the server work out the country and city from the request's IP address.
- **The empty location** (`location=`) - on a **begin_session** request, the server records the country and city as "Unknown", removes stored coordinates, and does not look up the IP address. This is how the SDK keeps a user's location off.

Location is **on** while "location" consent is given and location tracking is allowed. Whether it is allowed is decided by the server's "Allow Location Tracking" setting (`lt`) while the SDK Behavior Settings contain it, and otherwise by the app: **disableLocation** turns it off, and **setLocation** with a value turns it back on. Otherwise location is **off**.

#### Sending Location

Every **begin_session** request carries the location:

- while location is on, all stored values that are not empty;
- while location is off, the empty location (`location=`).

The SDK sends a separate **location request** with the stored values when setLocation is called, or stored values become usable because consent was given, and either:

- the begin_session of the current session was already sent, or
- no begin_session will be sent: "sessions" consent is not given, or the server turned session tracking off.

Otherwise, the values wait for the next begin_session. A separate location request leaves out the IP address, because the server uses it only with begin_session; the stored IP address goes with the next begin_session.

The SDK sends a separate **location erase request** (`location=`):

- when the app calls disableLocation, unless the server's settings contain `lt` true;
- when "location" consent is removed;
- when the server turns "Allow Location Tracking" off;
- when the server's settings no longer contain `lt` true while the app has turned location off;
- at the end of init, when location is off and no begin_session will be sent. While consent is required and not given, this request goes out without any consent. That may change (see User Consent).

**Open issue:** the server applies the empty location only on a begin_session request and ignores a separate location erase request. A location that was already recorded therefore stays on the user's profile until a begin_session carries `location=`. The server is to be changed to honor the separate erase request, possibly with a dedicated parameter that means "location is off on the SDK side". This section needs an update once that change is decided.

#### Server Setting

The SDK Behavior Settings key `lt` ("Allow Location Tracking" in the dashboard) takes precedence over the app's own choice in both directions, like every other behavior setting:

- When the settings contain `lt` false, location tracking is off. When it turns off, the SDK clears the stored values and sends a location erase request. While it is off, setLocation calls are ignored, and every begin_session carries the empty location, so the server records no location at all, not even from the IP address.
- When the settings contain `lt` true, location tracking is on, also when the app turned it off with disableLocation: the next begin_session lets the server work out the location from the IP address, and setLocation calls are accepted. Cleared values are not restored.
- When the settings don't contain `lt`, the app's own choice applies: disableLocation turns location off, and setLocation with a value turns it back on. The app does not need to call setLocation to end an off state that came from the server.
- Consent applies on top of the setting: without "location" consent, location stays off whatever the server sends.

#### Networking and Params

Four location parameters can be sent to the server:

```text
country_code : country code, in the two-letter ISO 3166-1 alpha-2 standard, in uppercase
city         : city name
location     : latitude and longitude in decimal degrees, separated by a comma, e.g. "52.52001,13.40495"
ip_address   : IP address
```

Location requests are sent to the **"/i"** endpoint, through the **request queue**.

Empty values are left out. The only empty parameter that is sent is the empty location (`location=`), which turns location off.

The server stores the country code as it is sent, and its IP lookups produce uppercase codes, so a lowercase "us" would show up as a different country than "US".

```text
# begin_session with location
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'begin_session=1' \
  --data 'country_code=DE' \
  --data 'city=Berlin' \
  --data 'location=52.52001,13.40495' \
  --data 'ip_address=203.0.113.7'

# Separate location request (no IP address)
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'country_code=DE' \
  --data 'city=Berlin' \
  --data 'location=52.52001,13.40495'

# Location erase request
curl --request POST \
  --url 'https://YOUR_SERVER/i' \
  --data 'location='
```

#### Storage

Location values and the off state set by disableLocation are kept in memory only, never in persistent storage. The methods above describe how values are replaced and how config values wait for consent.

#### Consent

The feature depends on the "location" consent. The "sessions" consent also affects it, because it decides whether begin_session requests are sent.

- **Consent given** - stored values (for example from the config) become usable: they go with the next begin_session, or in a separate location request (see Sending Location). If the app turned location off with disableLocation, it stays off.
- **Consent removed** - the SDK clears the stored values and sends a location erase request. Every following begin_session carries the empty location until consent is given again.

### Test scenarios

Some sample situations for handling location. Unless stated otherwise, all consents are given and sessions are tracked automatically.

**1) Dev Sets Location Sometime After Init**
init without location
begin_session (no location parameters; the server works out the location from the IP address)
setLocation(gps) (location request with gps)
end_session
begin_session (with location - gps)
end_session
begin_session (with location - gps)
end_session

**2) Dev Sets Location During Init and a Separate Call**
init with location (city, country)
begin_session (with location - city, country)
setLocation(gps) (location request with gps; city and country are cleared)
end_session
begin_session (with location - gps)
end_session

**3) Dev Sets Location Before the First begin_session**
init with location (city, country)
setLocation(gps, ipAddress) (no request, as begin_session is still to come)
begin_session (with location - gps, ipAddress)
setLocation(city, country, gps2) (location request with city, country, gps2)
end_session
begin_session (with location - city, country, gps2)
end_session

**4) No Sessions Consent**
init with location (city, country, ipAddress), only "location" consent given
end of init (location request with city, country; no IP address)
setLocation(gps) (location request with gps)

**5) Consent Given After Init**
init with location (city, country), consent required, no consent given yet
end of init (location erase request, as location is off and no begin_session will be sent)
"location" and "sessions" consent given
begin_session (with location - city, country)

**6) Dev Disables Location Before Consent**
init without location, consent required, no consent given yet
end of init (location erase request, as location is off and no begin_session will be sent)
disableLocation() (location erase request)
"location" and "sessions" consent given
begin_session (with location=, as location stays off)
setLocation(city, country) (location request with city, country)
end_session
begin_session (with location - city, country)
end_session

**7) Server Turns Location Tracking Off**
init with location (city, country)
begin_session (with location - city, country)
"Allow Location Tracking" turned off (location erase request; stored values cleared)
setLocation(gps) (ignored)
end_session
begin_session (with location=)
"Allow Location Tracking" turned on
end_session
begin_session (no location parameters; the server works out the location from the IP address)
end_session

**8) Server Turns Location Tracking On While the App Turned It Off**
init with disableLocation in the config
begin_session (with location=)
behavior settings with "Allow Location Tracking" on (`lt` true) arrive
end_session
begin_session (no location parameters; the server works out the location from the IP address)
behavior settings without `lt` arrive (the app's disableLocation applies again: location erase request)
end_session
begin_session (with location=)
end_session
