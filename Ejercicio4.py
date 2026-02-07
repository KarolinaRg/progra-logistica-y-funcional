# Datos de ejemplo
logs = [
    ("192.168.1.1", "/home", "Chrome"),
    ("192.168.1.2", "/login", "Firefox"),
    ("192.168.1.1", "/dashboard", "Chrome"),
    ("192.168.1.3", "/home", "Edge"),
    ("192.168.1.2", "/home", "Firefox")
]

# 1. Crear un diccionario donde cada IP tenga un conjunto de URLs visitadas.
ip_urls = {}
for ip, url, _ in logs:
    if ip not in ip_urls:
        ip_urls[ip] = set()
    ip_urls[ip].add(url)
print("IPs y URLs visitadas:")
print(ip_urls)

# 2. Calcular cuántas veces se visitó cada URL.
url_visitas = {}
for _, url, _ in logs:
    if url not in url_visitas:
        url_visitas[url] = 0
    url_visitas[url] += 1
print("\nVisitas por URL:")
print(url_visitas)

# 3. Determinar cuál fue el navegador más utilizado.
navegadores = {}
for _, _, navegador in logs:
    if navegador not in navegadores:
        navegadores[navegador] = 0
    navegadores[navegador] += 1
navegador_mas_usado = max(navegadores, key=navegadores.get)
print("\nNavegador más utilizado:")
print(navegador_mas_usado)

# 4. Obtener una lista ordenada de IPs únicas.
ips_unicas = sorted(set(ip for ip, _, _ in logs))
print("\nIPs únicas ordenadas:")
print(ips_unicas)