import schedule
import time
import subprocess

def job():
    print("Running my script...")
    # Replace this with the path to your Python script
    subprocess.run(["python", "E:/PycharmProjects/bizbuysell_scraper_ver1.0/run.py"])

# Schedule to run every day at 08:00 AM
schedule.every().day.at("12:08").do(job)

print("Daily scheduler is running... Press Ctrl+C to stop.")

# Keep the scheduler running
while True:
    schedule.run_pending()
    time.sleep(60)
