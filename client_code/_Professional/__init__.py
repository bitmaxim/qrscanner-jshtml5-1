
  def onScanSuccess_py(self, result):
    alert('Py ' + result)
    # to add code here to return to Home
    
  def onScanError(self, errMsg):
    alert('Py ' + errMsg)

  def form_show(self, **event_args):
    """This method is called when the HTML panel is 