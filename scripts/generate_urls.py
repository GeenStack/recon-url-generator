#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Генератор URL из поддоменов и портов
Объединяет данные от recon-subdomains-enumeration и recon-port-scanner
"""

import json
import sys
from datetime import datetime, timezone
from typing import Dict, List, Set

def load_subdomains_data(filepath: str) -> Dict:
    """Загрузка данных от subdomain enumeration"""
    with open(filepath, 'r') as f:
        return json.load(f)

def load_ports_data(filepath: str) -> Dict:
    """Загрузка данных от port scanner"""
    with open(filepath, 'r') as f:
        return json.load(f)

def extract_http_ports(ports_data: Dict) -> Dict[str, List[str]]:
    """
    Извлечение HTTP/HTTPS портов для каждого IP
    Возвращает: {ip: [порты]}
    """
    ip_ports = {}
    
    for host in ports_data.get('hosts', []):
        ip = host.get('ip')
        if not ip:
            continue
            
        http_ports = []
        for port_info in host.get('ports', []):
            port = port_info.get('port')
            service_name = port_info.get('service', {}).get('name', '').lower()
            
            # Определяем HTTP/HTTPS порты
            if port in ['80', '8080', '8000', '8888', '3000', '5000'] or 'http' in service_name:
                http_ports.append(port)
            elif port in ['443', '8443'] or 'https' in service_name or 'ssl' in service_name:
                http_ports.append(port)
        
        if http_ports:
            ip_ports[ip] = http_ports
    
    return ip_ports

def generate_urls(subdomains_data: Dict, ip_ports: Dict[str, List[str]]) -> Dict[str, List[str]]:
    """
    Генерация URL комбинаций
    Возвращает: {ip: [urls]}
    """
    ip_urls = {}
    
    for ip_info in subdomains_data.get('ips', []):
        ip = ip_info.get('ip')
        subdomains = ip_info.get('subdomains', [])
        
        if not ip:
            continue
        
        # Получаем порты для этого IP
        ports = ip_ports.get(ip, [])
        
        if not ports:
            # Если портов нет, пропускаем
            continue
        
        urls = []
        
        # Генерируем URL с доменными именами
        for subdomain in subdomains:
            for port in ports:
                # Определяем протокол
                if port in ['443', '8443']:
                    protocol = 'https'
                else:
                    protocol = 'http'
                
                # Генерируем URL
                if (protocol == 'http' and port == '80') or (protocol == 'https' and port == '443'):
                    # Стандартные порты - не указываем в URL
                    url = f"{protocol}://{subdomain}"
                else:
                    # Нестандартные порты - указываем
                    url = f"{protocol}://{subdomain}:{port}"
                
                urls.append(url)
        
        # Генерируем URL с IP-адресом
        for port in ports:
            # Определяем протокол
            if port in ['443', '8443']:
                protocol = 'https'
            else:
                protocol = 'http'
            
            # Генерируем URL с IP
            if (protocol == 'http' and port == '80') or (protocol == 'https' and port == '443'):
                # Стандартные порты - не указываем в URL
                url = f"{protocol}://{ip}"
            else:
                # Нестандартные порты - указываем
                url = f"{protocol}://{ip}:{port}"
            
            urls.append(url)
        
        if urls:
            ip_urls[ip] = urls
    
    return ip_urls

def generate_report(subdomains_file: str, ports_file: str, output_file: str):
    """Генерация итогового отчета"""
    
    print(f"[*] Loading subdomains data from {subdomains_file}")
    subdomains_data = load_subdomains_data(subdomains_file)
    
    print(f"[*] Loading ports data from {ports_file}")
    ports_data = load_ports_data(ports_file)
    
    print(f"[*] Extracting HTTP/HTTPS ports...")
    ip_ports = extract_http_ports(ports_data)
    print(f"[+] Found {len(ip_ports)} IPs with HTTP/HTTPS ports")
    
    print(f"[*] Generating URL combinations...")
    ip_urls = generate_urls(subdomains_data, ip_ports)
    print(f"[+] Generated URLs for {len(ip_urls)} IPs")
    
    # Подсчет статистики
    total_urls = sum(len(urls) for urls in ip_urls.values())
    
    # Формирование отчета
    report = {
        'scan_date': datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'tool_info': {
            'name': 'recon-url-generator',
            'version': '1.0.0'
        },
        'input_sources': {
            'subdomains': subdomains_file,
            'ports': ports_file
        },
        'statistics': {
            'total_ips': len(ip_urls),
            'total_urls': total_urls
        },
        'results': []
    }
    
    # Добавляем результаты для каждого IP
    for ip, urls in sorted(ip_urls.items()):
        report['results'].append({
            'ip': ip,
            'url_count': len(urls),
            'urls': sorted(urls)
        })
    
    # Сохранение отчета
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    
    print(f"\n[+] Report generated: {output_file}")
    print(f"[+] Total IPs: {len(ip_urls)}")
    print(f"[+] Total URLs: {total_urls}")
    
    return report

if __name__ == '__main__':
    if len(sys.argv) != 4:
        print("Usage: python3 generate_urls.py <subdomains_json> <ports_json> <output_json>")
        print("Example: python3 generate_urls.py subdomains.json ports.json urls.json")
        sys.exit(1)
    
    subdomains_file = sys.argv[1]
    ports_file = sys.argv[2]
    output_file = sys.argv[3]
    
    generate_report(subdomains_file, ports_file, output_file)
