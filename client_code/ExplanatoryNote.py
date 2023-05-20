import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
# P Redho, August 13, 2022

# A QR code scanner component is essential in for my plan to build mobile apps to connect to our company's
# backend databases. In every no-code/low-code tool that I studied, I checked the availability of such
# a component, and tested its ease of use. I have not seen a satisfactory cross-platform one before Anvil.

# When I started with Anvil, I found an example in the forum. I was not satisfied with that because it works
# by taking a picture and upload to the server to be decoded. That doesn't look like the normal qr scanner
# seen in other mobile apps. When searching for qr scanner example on youtube I found the first one:

# https://www.youtube.com/watch?v=24lVbqEvyMs&t=96s

# It is Js code using a Js library Instascan. So I thought I would try to do it with the Python-JavaScript
# bridge functionality promised in the Anvil docs. After many hours of reading and rereading the docs 
# I finally succeeded (form _Simple in this app). So I thought I should document and share the tips-and-tricks
# here. But I must declare that since I am not familiar with neither Js nor Py, some of my observations below
# may not be entirely correct. 

# Here's how it is done:

# a) We have to use a custom-html page and insert the js snippet into the "custom html" editor on 
# the "Design" tab.

# b) According to the Js snippet provider we would require external libraries like these

# <script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.3.1/jquery.min.js"></script>
# <script src="https://rawgit.com/schmich/instascan-builds/master/instascan.min.js"></script>

# But the first one is for jquery and is not necessary (see https://anvil.works/docs/client/javascript
# section "Already included JavaScript"). The second line can be added in the "custom Html" together
# with the Js snippet. However, if we are going to be coding the Py equivalent of the Js functions
# in the "Code" tab, we would need to add on the "code"

# from anvil.js.window import Instascan

# Then this external library call should be added in the "Native Library". Otherwise the Py compiler
# cannot find the reference to the Instascan functions.

# c) Since we have to receive the scan result into Py to be used on other parts of the app, my first
# attempt was to map the Js functions into Py and operate them in Py. See my request for help:

# https://anvil.works/forum/t/guidance-requested-for-js-to-py/13921/12

# However slowly I realized that because of the async nature of the Js functions (in getting device
# camera info and getting a scan result (it takes time to aim the camera on the qr code), converting
# the Js functions into Py is just too complex, at least for a newbie. So eventually I decided to
# leave the whole scanning function in Js. I would just focus on starting the scanning process from
# the Py side and receiving the scan result on the Py side. So I reorganize the Js snippet to place
# the entry point into a function:
  
# function scanQrCode() {
#   Instascan.Camera.getCameras().then(startScan).catch(getCamErr);
#   scanner.addListener('scan', onScanSuccess_js);
# }

# And on the Py side, I call the Js function when the form is shown:

#   def form_show(self, **event_args):
#     """This method is called when the HTML panel is shown on the screen"""
#     self.call_js('scanQrCode')

# I can also make the call in a button_click event handler. Then on the Js side, in the scanner
# callback function, I place a call to the Py side to return the scan result.

# function onScanSuccess_js(content) {
#   scanner.stop();
#   anvil.call(videoElement, 'onScanSuccess_py', content);
# }

# Eventhough the docs says we can use Python functions as callbacks

# (https://anvil.works/docs/client/javascript/accessing-javascript section "Using Pythin functions
#  as callbacks")

# I have not seen an example how to do it.

# d) The "videoElement" in the call to return the scan result to Py comes from the Instascan library
# requirement in the html: 
#   <video id="preview"></video>
  
# It is assigned in Js as 
#   let videoElement = document.getElementById('preview');

# I find that using this element in anvil.call makes it work correctly, despite what the Docs say
# in the section "Calling Python from JavaScript". So in other uses of Js code even when there is
# no requirement for a placeholder element like "video", I would add one <div> for use in anvil.call.

# In short, the approach is:

# i) I leave the Js snippet as it is except to reorganize it for readability and ready for call;
# ii) Execute the Js function from Py and return the result to Py.

# Using the same approach I could quickly customize another Js library Html5QrcodeScanner

# https://github.com/mebjas/html5-qrcode (in form "_Professional").

# This one has a view finder that makes it look better.

# PS: Just in case you find this app uncompleted, it is because I wasn't planning to make it
# a full demo. I am going to study the navigation technique in my other app. When I have learned
# that I would come back to complete this one.