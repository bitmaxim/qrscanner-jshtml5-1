from ._anvil_designer import _ProfessionalTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import anvil.js

class _Professional(_ProfessionalTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    
  def onScanSuccess_py(self, result):
    alert('Py ' + result)
    # to add code here to return to Home
    
  def onScanError(self, errMsg):
    alert('Py ' + errMsg)

  def form_show(self, **event_args):
    """This method is called when the HTML panel is shown on the screen"""
    self.call_js('scanQrCodeHtml5')

