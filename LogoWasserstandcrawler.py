# -*- coding: utf-8 -*-
"""
Created on Sat Sep 20 22:10:05 2025

@author: chr
"""

import numpy as np
#import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.ticker import LinearLocator
import scipy.optimize as scopt
import scipy.fftpack as scfft

import requests
#r = requests.get("https://vibeventure.de")


login_url="http://192.168.2.241/logo_login.shtm"
r = requests.post("http://192.168.2.241:80")
r = requests.post("http://192.168.2.241/logo_login.shtm")
#print (r.content)


login_data = {
    #'username': 'Web User',
    'password': '',
    'submit': 'button_login'  # Beispiel: der Name des Submit-Buttons
}

# Session erstellen, um Cookies und Sitzungsinformationen zu verwalten
session = requests.Session()

# Login POST-Anfrage senden
login_response = session.post(login_url, data=login_data)
print (login_response.content)

#r = requests.post("http://192.168.2.241//logo_system_01.shtm?!App-Language=1&Security-Hint=1612")


#r = requests.get("https://192.168.2.241 HTTP/1.1")
#print (r.content)
# pload = {'username':'Pythonskript','password':''} 
# r = requests.post("http://192.168.2.241/logo_system_01.shtm:80", pload)
# print (r.content)