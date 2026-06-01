import threading
import queue
import random
import time


class producer_consumer:
    def __init__(self, queue_size=10):
        self.queue = queue.Queue(maxsize=queue_size)

    def producer(self):
        while True:
            value = random.randint(1, 100)
            if self.queue.full() == False:
                self.queue.put(value)
                print("Создано значение: " + str(value))
            delay = random.uniform(0.5, 2.5)
            time.sleep(delay)

    def consumer(self):
        while True:
            if self.queue.empty() == False:
                value = self.queue.get()
                print("Обработано значение: " + str(value))
                self.queue.task_done()
            delay = random.uniform(0.5, 2.5)
            time.sleep(delay)

    def run(self):
        producer_thread = threading.Thread(target=self.producer)
        consumer_thread = threading.Thread(target=self.consumer)
        producer_thread.start()
        consumer_thread.start()
        time.sleep(10)
        print("Работа завершена.")
        producer_thread.join()
        consumer_thread.join()


def main():
    syp = producer_consumer()
    syp.run()


if __name__ == "__main__":
    main()