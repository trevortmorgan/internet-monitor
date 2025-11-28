#!/usr/bin/env python3
"""
Internet speed and connectivity monitor
Checks internet speed at regular intervals using Speedtest.net
"""

import time
import json
from datetime import datetime
import speedtest


class InternetMonitor:
    def __init__(self, config_path='config.json'):
        self.config = self.load_config(config_path)
        self.check_interval = self.config.get('check_interval', 30)
        self.log_file = self.config.get('log_file', 'monitor.log')

    def load_config(self, config_path):
        """Load configuration from JSON file"""
        try:
            with open(config_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Config file not found: {config_path}")
            print("Please create a config.json file")
            exit(1)

    def check_connection(self):
        """Run speed test and return download/upload speeds"""
        try:
            # Create a fresh speedtest instance each time
            st = speedtest.Speedtest(secure=True)

            # Get best server based on ping
            st.get_best_server()

            # Run download test
            download_speed = st.download() / 1_000_000  # Convert to Mbps

            # Run upload test
            upload_speed = st.upload() / 1_000_000  # Convert to Mbps

            # Get ping
            ping = st.results.ping

            result = f"Down: {download_speed:.2f} Mbps | Up: {upload_speed:.2f} Mbps | Ping: {ping:.2f}ms"
            return True, result

        except speedtest.ConfigRetrievalError as e:
            return False, f"Config error: {str(e)}"
        except Exception as e:
            return False, str(e)

    def log_result(self, success, data):
        """Log the check result to file and console"""
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        status = "✓ CONNECTED" if success else "✗ DISCONNECTED"
        message = f"[{timestamp}] {status} - {data}"

        print(message)

        with open(self.log_file, 'a') as f:
            f.write(message + '\n')

    def run(self):
        """Main monitoring loop"""
        print(f"Starting Internet Monitor...")
        print(f"Check interval: {self.check_interval} seconds")
        print(f"Logging to: {self.log_file}")
        print("-" * 50)

        try:
            while True:
                success, data = self.check_connection()
                self.log_result(success, data)
                time.sleep(self.check_interval)

        except KeyboardInterrupt:
            print("\n\nMonitoring stopped by user")


if __name__ == "__main__":
    monitor = InternetMonitor()
    monitor.run()
