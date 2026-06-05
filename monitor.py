import os
import time
import yaml
import requests
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class LogHandler(FileSystemEventHandler):
    def __init__(self, config):
        self.config = config
        self.last_position = {}

    def on_modified(self, event):
        if not event.is_directory and event.src_path.endswith(self.config['file_extension']):
            self.process_log(event.src_path)

    def process_log(self, file_path):
        try:
            with open(file_path, 'r') as f:
                if file_path in self.last_position:
                    f.seek(self.last_position[file_path])
                else:
                    f.seek(0, os.SEEK_END)
                
                new_lines = f.readlines()
                self.last_position[file_path] = f.tell()

                for line in new_lines:
                    for pattern in self.config['patterns']:
                        if pattern.lower() in line.lower():
                            self.send_alert(line, file_path)
        except Exception as e:
            logging.error(f"Error processing {file_path}: {e}")

    def send_alert(self, message, source):
        token = self.config['telegram_token']
        chat_id = self.config['telegram_chat_id']
        text = f"🚨 *Security Alert*\n\n*Source:* `{source}`\n*Event:* `{message.strip()}`"
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        try:
            requests.post(url, json={'chat_id': chat_id, 'text': text, 'parse_mode': 'Markdown'})
            logging.info(f"Alert sent for pattern match in {source}")
        except Exception as e:
            logging.error(f"Failed to send alert: {e}")

def main():
    with open('config.yaml', 'r') as f:
        config = yaml.safe_load(f)

    event_handler = LogHandler(config)
    observer = Observer()
    observer.schedule(event_handler, path=config['log_dir'], recursive=False)
    observer.start()
    logging.info(f"Monitoring started on {config['log_dir']}")

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
    observer.join()

if __name__ == "__main__":
    main()
