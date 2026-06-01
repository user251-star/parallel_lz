import subprocess
import threading
import time
import random


class Pinggg:
    def __init__(self):
        self.ipad = []
        for i in range(10):
            a = str(random.randint(0, 255))
            b = str(random.randint(0, 255))
            c = str(random.randint(0, 255))
            d = str(random.randint(0, 255))
            ip = a + "." + b + "." + c + "." + d
            self.ipad.append(ip)

    def ping(self, ip):
        result = subprocess.run(["ping", "-c", "3", ip], capture_output=True)
        if result.returncode == 0:
            status = "up"
        else:
            status = "down"
        print(ip + " is " + status)

    def vremy(self):
        start1 = time.time()
        for ip in self.ipad:
            self.ping(ip)
        time1 = time.time() - start1
        print("Время выполнения (однопоточно): %.2f сек." % time1)
        start2 = time.time()
        my_threads = []
        for ip in self.ipad:
            t = threading.Thread(target=self.ping, args=(ip,))
            t.start()
            my_threads.append(t)
        for t in my_threads:
            t.join()

        time2 = time.time() - start2
        print("Время выполнения (многопоточно): %.2f сек." % time2)
        if time2 < time1:
            print("Многопоточный ловче.")
        else:
            print("Однопоточный ловче.")


def main():
    pinggg = Pinggg()
    pinggg.vremy()

if __name__ == "__main__":
    main()