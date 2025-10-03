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
import re

import requests
#r = requests.get("https://vibeventure.de")

import base64
#pycryptodome

# Function to simulate the DES or RSA encryption (you might need a library for this)
def encrypt_data(data, encryption_type, key1=None, key2=None):
    # Placeholder: You need to implement or use a library for RSA or TDES encryption
    if encryption_type == "ASYM":
        # Encrypt using RSA (example, you should use a proper RSA encryption library like `pycryptodome`)
        # encrypted_data = rsa_encrypt(data)
        return base64.b64encode(data.encode('utf-8')).decode('utf-8')
    elif encryption_type == "SYM" and key1 and key2:
        # Encrypt using TDES (example, you should use pycryptodome or a similar library)
        # encrypted_data = tdes_encrypt(data, key1, key2)
        return base64.b64encode(data.encode('utf-8')).decode('utf-8')
    else:
        # No encryption (just base64 encoding for example)
        return base64.b64encode(data.encode('utf-8')).decode('utf-8')


if False:
    login_url="http://192.168.2.241/logo_login.shtm"
    ajax_url = "http://192.168.2.241/AJAX"
    #r = requests.post("http://192.168.2.241:80")
    r = requests.post("http://192.168.2.241/logo_login.shtm")
    print (r.content)
    
    
    # Session erstellen, um Cookies und Sitzungsinformationen zu verwalten
    session = requests.Session()
    
    
    # Variables (you will need to retrieve these or generate them as per your system)
    strFunction = "UAMCHAL"
    #3,4,2004643049,3611566350,3426405374,199845702
    #: "UAMCHAL:3,4,261250491,2159742034,1391409011,1582679706"
    strParameter = "3,4,2004643049,3611566350,3426405374,199845702"
    #strParameter = "3,4,1234567890,0987654321,1122334455,5566778899"  # Replace with actual key values
    encryption_type = "ASYM"  # or "SYM"
    key1 = None  # Set if using SYM
    key2 = None  # Set if using SYM
    
    # Build the request string
    request_data = f"{strFunction}:{strParameter}"
    
    # Encrypt the data (if needed)
    encrypted_data = encrypt_data(request_data, encryption_type, key1, key2)
    
    # Prepare the headers
    headers = {
        "App-Language": "1",  # Or any language ID
        "Security-Hint": "1612" if encryption_type == "ASYM" else "",  # Only needed for encryption
    }
    
    # Send the POST request to the '/AJAX' endpoint
    url = "http://192.168.2.241/AJAX"  # Replace with your Siemens Logo! controller's IP
    #ajaxrespons=session.post(url=url,data=encrypt_data,head=headers)
    #r = requests.post("http://192.168.2.241//logo_system_01.shtm?!App-Language=1&Security-Hint=1612")
    request_body=encrypted_data
    request_body='UAMCHAL:3,4,2975719507,244509665,899925222,972496125'
    ajaxrespons=session.post(ajax_url, headers=headers, data=request_body)
    ajaxresponstext=ajaxrespons.text
testrespons='700,4294967291,2200946892'
responssplit=re.split(',',testrespons)
#check if icpcode 200

#check if massage are three numbers
if not len(responssplit.length)==3:
    {
    print('ajax1 respons has wrong format')
    }
elif not int(responssplit)==700:
    {
     print('not 700')
    }
    
#r = requests.get("https://192.168.2.241 HTTP/1.1")
#print (r.content)
# pload = {'username':'Pythonskript','password':''} 
# r = requests.post("http://192.168.2.241/logo_system_01.shtm:80", pload)
# print (r.content)

#http://192.168.2.241/logo_td_01.shtm?!App-Language=1&Security-Hint=null
# login_data = {
#     #'username': 'Web User',
#     'passwordApp-Language': '1',
#     'Security-Hint': 'null'  # Beispiel: der Name des Submit-Buttons
#     }
# r_td=requests.post("http://192.168.2.241/logo_td_01.shtm", data=login_data)
# print('r_tdresponse')
# print(r_td.content)