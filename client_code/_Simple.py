from ._anvil_designer import _SimpleTemplate
from anvil import *
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server
import anvil.js

class _Simple(_SimpleTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run when the form opens.
    
  def onScanSuccess_py(self, result):
    alert('Py ' + result)
    # to add code here to return to Home

  def form_show(self, **event_args):
    """This method is called when the HTML panel is shown on the screen"""
    self.call_js('scanQrCode')

  def form_hide(self, **event_args):
    """This method is called when the HTML panel is removed from the screen"""
    pass

  def form_refreshing_data_bindings(self, **event_args):
    """This method is called when refreshing_data_bindings is called"""
    pass

  def button_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    get_open_form().content_panel.clear()




