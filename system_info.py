import platform
import socket
import getpass
import datetime


def get_system_info():

    return {

        "Computer": socket.gethostname(),

        "User": getpass.getuser(),

        "OS": platform.system() + " " + platform.release(),

        "Processor": platform.processor(),

        "Python": platform.python_version(),

        "Time": datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    }