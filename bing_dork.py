#!/usr/bin/env python3
"""
🐉 BING DORK PARSER - DEEP SEARCH
20 Threads | Deep Parsing | Bing Search
"""

import os
import sys
import re
import time
import random
import requests
import threading
from datetime import datetime
from queue import Queue
from urllib.parse import quote_plus

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0"
]

class BingDorkParser:
    def __init__(self, threads=20):
        self.threads = threads
        self.results = []
        self.dorks = []
        self.lock = threading.Lock()
        self.queue = Queue()
        self.stats = {
            'total': 0,
            'found': 0,
            'errors': 0,
            'pages': 0
        }
    
    def parse_bing(self, dork, pages=10):
        """Parse Bing with dork"""
        results = []
        for page in range(0, pages):
            try:
                url = f"https://www.bing.com/search?q={quote_plus(dork)}&first={page*10+1}"
                headers = {'User-Agent': random.choice(USER_AGENTS)}
                response = requests.get(url, headers=headers, timeout=30)
                
                if response.status_code == 200:
                    urls = re.findall(r'<a href="(https?://[^"]+)"', response.text)
                    for u in urls:
                        if 'bing' not in u and 'microsoft' not in u:
                            results.append(u)
                    
                    self.stats['pages'] += 1
                    self.stats['found'] += len(urls)
                else:
                    self.stats['errors'] += 1
            except:
                self.stats['errors'] += 1
            
            time.sleep(random.uniform(1, 3))
        
        return results
    
    def deep_parse(self, url):
        """Deep parse a URL for SQLi vulnerabilities"""
        try:
            headers = {'User-Agent': random.choice(USER_AGENTS)}
            response = requests.get(url, headers=headers, timeout=30)
            
            if response.status_code == 200:
                # Check for SQL errors
                sql_errors = ['sql', 'mysql', 'error', 'warning', 'syntax', 'column', 'table']
                found = []
                for error in sql_errors:
                    if error in response.text.lower():
                        found.append(error)
                
                if found:
                    return {
                        'url': url,
                        'vulnerable': True,
                        'signs': found,
                        'length': len(response.text)
                    }
                else:
                    return {
                        'url': url,
                        'vulnerable': False,
                        'signs': [],
                        'length': len(response.text)
                    }
            return None
        except:
            return None
    
    def run(self, dork, pages=10):
        """Main runner"""
        print(f"\n🔍 Searching Bing for: {dork}")
        print(f"📊 Pages: {pages} | Threads: {self.threads}")
        
        # Search Bing
        urls = self.parse_bing(dork, pages)
        self.stats['total'] = len(urls)
        
        print(f"✅ Found {len(urls)} URLs")
        print("\n🔄 Deep parsing URLs for SQLi...")
        
        # Deep parse
        results = []
        with ThreadPoolExecutor(max_workers=self.threads) as executor:
            futures = [executor.submit(self.deep_parse, url) for url in urls]
            for future in as_completed(futures):
                try:
                    result = future.result()
                    if result and result['vulnerable']:
                        results.append(result)
                except:
                    pass
        
        self.results = results
        
        print(f"\n✅ Found {len(results)} vulnerable URLs")
        return results
    
    def save_results(self, filename=None):
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"dork_results_{timestamp}.txt"
        
        with open(filename, 'w') as f:
            f.write("# " + "="*60 + "\n")
            f.write("# 🐉 BING DORK RESULTS\n")
            f.write(f"# Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write("# " + "="*60 + "\n\n")
            
            for result in self.results:
                f.write(f"URL: {result['url']}\n")
                f.write(f"Signs: {', '.join(result['signs'])}\n")
                f.write("-"*40 + "\n")
        
        return filename