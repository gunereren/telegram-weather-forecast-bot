from apscheduler.schedulers.background import BackgroundScheduler
from weather import get_weather
from notifier import test_message_sender


def job():
    test_message_sender()


if __name__ == "__main__":
    scheduler = BackgroundScheduler()
    scheduler.add_job(job, "cron", minute=0)
    scheduler.start()

    print("Weather Notifier started...")
    while True:
        pass
