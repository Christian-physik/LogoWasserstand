# -*- coding: utf-8 -*-
"""
Created on Sat Sep 20 22:10:05 2025

@author: chr

This script automatically accesses values from a Siemens LOGO! controller.
It does this by simulating the access that normally happens through a web browser.

For a human user, the browser access looks as follows:

    -Enter the IP address in the browser.
    -A login page appears with a password text field and a “Log On” button.
    -Press the login button.
    -You are redirected to the logo_system_01 page, which contains a link called LOGO! TD.
    -The link leads to the TD webpage, where the LOGO display and its data are shown.
    -The data is automatically updated.

To automatically access the data, the browser connection was analyzed using Wireshark and Firefox’s Web Developer Tools (F12).
The updating of the data is triggered by a simple HTTP request with data=MSGGET:td,1, but this only works after a successful login.

The server sends multiple script files (presumably JavaScript) together with the login page. These scripts control the login process on the client side.
The scripts are in plaintext, and their functionality is implemented in Python in this script.

The script files are:

    ajax.js – creates HTTP requests
    encrypt.js – cryptographic functions
    login.js – controls the login process, mainly through the functions Login(), LoginHandlerStep1(), and LoginHandlerStep2()

The login works as follows:

    -The client creates four random key halves (1A1, 1A2, 1B1, and 1B2) and uses them to create keys 1A and 1B (see login.js lines 118–123).
    -These keys are sent RSA-encrypted as an AJAX request to the server. The public RSA key is found in encrypt.js.
    -The server (LOGO!) sends back a response consisting of three numbers:
        The first number is a status code, with 700 = OK.
        The second number is called m_iRef.
        The third number is called m_iKey2.

    -LoginHandlerStep1() processes these numbers.
    -It creates a password token from the password and m_iKey2.
    -It creates a ServerChallengeToken from keys 1A, 1B, and m_iKey2.
    -A reply message is prepared, consisting of the hardcoded username, the password token, and the ServerChallengeToken.
    -The code suggests encrypting the reply message symmetrically (DES) using keys 1A and 1B. The encryption is not applied because a doEncrypt flag is set to False (possibly due to a setting in the LOGO).  
    -The reply message is sent as an AJAX request.
    -The server sends a confirmation message, which is checked by LoginHandlerStep2().

The key generation and RSA encryption have not yet been implemented. Instead, a previous login was captured, and the keys and corresponding messages were reused.
The second request was implemented because m_iKey2 changes with every connection.

It appears that the server cancels the login after about one minute without further requests. Therefore, the script performs a login process before each data request."""

import numpy as np
#import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib import cm
from matplotlib.ticker import LinearLocator
import scipy.optimize as scopt
import scipy.fftpack as scfft
import re
import time

import requests
#r = requests.get("https://vibeventure.de")

import base64
#pycryptodome

import importlib.util
def module_from_file(module_name, file_path): #loades other phytonfiles as subroutines
    spec = importlib.util.spec_from_file_location(module_name, file_path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

ipadres="192.168.2.241"
targetvalueindex=12
accessintervall=5*60 #in seconds
numberofaccess=10


#fwfp=module_from_file('fitwithfixedparamater', 'fitwithfixedparamater.py')
loginStep1=module_from_file('linearctypter', 'linearctypter.py')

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

login_url="http://"+ipadres+"/logo_login.shtm"
ajax_url = "http://"+ipadres+"/AJAX"
def StartConection():
    login_url="http://"+ipadres+"/logo_login.shtm"
    ajax_url = "http://"+ipadres+"/AJAX"
    #request loginpage
    try:
        r = requests.post("http://"+ipadres+"/logo_login.shtm")#ConnectionError:
    except(ConnectionError):
        return(False,'no conection')

    
    
    # Session erstellen, um Cookies und Sitzungsinformationen zu verwalten
    session = requests.Session()
    
    if False:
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
        url = "http://"+ipadres+"/AJAX"  # Replace with your Siemens Logo! controller's IP
        #ajaxrespons=session.post(url=url,data=encrypt_data,head=headers)
        #r = requests.post("http://192.168.2.241//logo_system_01.shtm?!App-Language=1&Security-Hint=1612")
        request_body=encrypted_data
    #resent a package that has been captured with wireshark
    key1A1 = 2366650898
    key1A2 = 953591668
    key1B1 = 3033640848
    key1B2 = 1671677747

    #request_body='UAMCHAL:3,4,2975719507,244509665,899925222,972496125'
    request_body='UAMCHAL:3,4,2366650898,953591668,3033640848,1671677747'
    headers = {
        "App-Language": "1",  # Or any language ID
        "Security-Hint": "1612" 
        }
    #sendt request
    try:
        ajaxrespons=session.post(ajax_url, headers=headers, data=request_body)
        ajaxresponstext=ajaxrespons.text
    except(ConnectionError):
        return(False,'no conection')

    
    
    password = ""  # Leeres Passwort
    
    responssplit=re.split(',',ajaxresponstext)
    #responssplit=re.split(',',testrespons)
    #todo check if icpcode 200
    
    #check if massage are three numbers
    if not len(responssplit)==3:
        
        print('ajax1 respons has wrong format')
        return(False,'ajax1 respons has wrong format')
        
    elif not int(responssplit[0])==700:
        
         print('not 700')
         return(False,'ajax1 respons denied')
        
    
    iRef = int(responssplit[1])
    ikey2 = int(responssplit[2])
    encrypted_token, iPasswordToken, iServerChallengeToken=loginStep1.encrypt_password_token(password, ikey2, key1A1, key1A2, key1B1, key1B2)

    
    header2 = {
        "App-Language": "1",  # Or any language ID
        "Security-Hint": str(iRef) 
        }
    request_body2="UAMLOGIN:Web User,"+str(iPasswordToken)+","+str(iServerChallengeToken)
    ajaxrespons2=session.post(ajax_url, headers=header2, data=request_body2)  
    
    responssplit2=re.split(',',ajaxrespons2.text)

    #todo check if icpcode 200
    
    #check if massage are three numbers
    if not len(responssplit2)==2:
        
        print('ajax2 respons has wrong format')
        return(False,'ajax2 respons has wrong format')
        
    elif not int(responssplit2[0])==700:#todo expect int(str) to fail
        
         print('not 700 from ajax2response')
         return(False,'ajax2 respons denied')
        

    m_iRef = int(responssplit2[1])
    
    
    login_data = {
        'passwordApp-Language': '1',
        'Security-Hint': str(m_iRef) 
        }


    login_data = {
        #'username': 'Web User',
        'passwordApp-Language': '1',
        'Security-Hint': str(m_iRef)  # Beispiel: der Name des Submit-Buttons
        }
    #r_td=requests.post("http://192.168.2.241/logo_td_01.shtm", data=login_data)
    r_td=session.get("http://"+ipadres+"/logo_td_01.shtm", data=login_data)
    return(True,session)

def requestdata(session):
    # request  update of dispalated valus
    r_td_ajax=session.post(ajax_url, data='MSGGET:td,1')
    
    #-> <msg id='1' type='d' wc='0' bgc='0'><o id='0' v='0' /><o id='1' v='0' /><o id='2' v='0' /><o id='3' v='0' /><o id='4' v='0' /><o id='5' v='0' /><p id='0' v='' /><p id='1' v='Verriege' /><p id='2' v='lt      ' /><p id='3' v='zu' /><p id='4' v='+921  ' /><p id='5' v='AUS     ' /><p id='6' v='00:00m' /><p id='7' v='AUS     ' /><p id='8' v='00:00m' /></msg>
    #MSGGET:td,1
    
    updatetext=r_td_ajax.text
    try:
        split1=re.split('id=',updatetext)

        #'4' v='+917  ' /><p 
        split2=re.split('v=',split1[targetvalueindex])[1]
        #'+917  ' /><p 
        split3=re.split(' /><',split2)[0]
        valuestr=split3[1:-1] #stutze anfürungszeichen
        #+918  
        return(True,valuestr)
    except(IndexError):
        return(False,'split indexerror')

def writedata(valuestr):
    timestamp=time.time()
    date=time.gmtime(timestamp)
    #strftime("%a, %d %b %Y %H:%M:%S +0000", gmtime())
    filenamedate=time.strftime("j%Y_m%m_d%d")
    filename='MesswerteTest/'+filenamedate+'.txt'
    
    print(filename)
    try:
    #file.write(str(timestamp)+'   '+str(valuestr)+'   '+str(date)+'\n')
        file = open(filename, "a")
        file.write(str(timestamp)+'   '+str(valuestr)+'\n')
        file.close()
    except(FileNotFoundError):
        print('FileNotFoundError')
            

filename='MesswerteTest/oktober5.txt'
#file = open(filename, "a")


try:
    for i in range(numberofaccess):
        print(i)
        suces1,session=StartConection()
        
        suces2,valuestring=False,session# default with errortext
        if suces1:
            suces2,valuestr=requestdata(session)
        writedata(valuestr)
        time.sleep(accessintervall)
except IndexError:
    pass
    