import json
from pathlib import Path
from enum import Enum

from PyQt5.Qt import *  # @UnusedWildImport
from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEnginePage

import hp11cDebug
from engine.calculator import HP11C, AngularMode, ErrorCondition
from engine.const import DisplayLabel


class HtmlBridge(QObject):
    textChanged = pyqtSignal(str, str)
    showLabel   = pyqtSignal(str, str)
    
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.onClick    = lambda tag: tag
        self.onKeyPress = lambda evt: evt.get("key", "")
        self.prefixed   = False
        

    @pyqtSlot(str)  
    def buttonClicked(self, tag):
        print(f"Klik ontvangen voor: {tag}")
        self.onClick(tag)

    
    @pyqtSlot(str)  
    def keyPressed(self, event):
        event = json.loads(event)
        # print(f"ontvangen voor: {event}")
        self.onKeyPress(event)

    
    @pyqtSlot()  
    def resync(self):
        print(f"ontvangen voor: MOUSE DOWN")
        self.prefixed = True

    
    # def showHideLabel(self, label: DisplayLabel, visible: bool):
    #     self.showLabel.emit(label.value, "hidden" if not visible else "visible")
        
        
    def displayText(self, text, label = DisplayLabel.displ):
        self.textChanged.emit(label.value, text)
        

        
    
class HP11cUI(QWebEngineView):

    contentFile = Path(__file__).parent.parent / "html/gui.html"
    
    class WebPage(QWebEnginePage):
        def javaScriptConsoleMessage(self, level, message, lineNumber, sourceID):
            return
            print(f"JsConsole({Path(sourceID).name}: {lineNumber}) - {message}")        

        
    def __init__(self):
        super().__init__()
        # self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        
        self.bridge  = HtmlBridge()
        self.channel = QWebChannel()
        self.channel.registerObject("backend", self.bridge)

        self.webPage = self.WebPage()
        self.webPage.setWebChannel(self.channel)
        self.webPage.loadFinished.connect(self.loadFinished)
        self.setPage(self.webPage)
        
        self.load(QUrl(f"file://{self.contentFile}"))
        self.setFixedSize(QSize(660, 440))
        self.calculator = HP11C()
        self.debugger   = hp11cDebug.HP11cDebugView(self.calculator)

        self.bridge.onClick     = self.keyClicked
        self.bridge.onKeyPress  = self.keyPressed
        
        self.show()
        self.calculator.buttons.help()
        
        
    def closeEvent(self, evt):
        self.debugger.close()
        super().closeEvent(evt)


    def load(self, url):
        super().load(url)
        QTimer.singleShot(500, lambda: self.sync())


    def _processCommand(self, call, *args, **kwargs):
        try:
            text = call(*args, **kwargs)
        except ErrorCondition as e:
            return f"error {e.nr}"
        
        if text == HP11C.QUIT:
            QApplication.instance().quit()
        
        self.debugger.sync()
        self.sync()
        
        
    def keyClicked(self, tag):
        if tag == HP11C.DEBUG:
            self.toggleDebugger()
        else:
            return self._processCommand(self.calculator.inputByTag, tag)


    def keyPressed(self, keyboardEvent):
        if keyboardEvent.get("key", "") == "?":
            self.toggleDebugger()
        else:
            return self._processCommand(self.calculator.inputByShortcutKey, **keyboardEvent)

        
    def toggleDebugger(self):
        if self.debugger.isVisible():
            self.debugger.close()
        else:
            self.debugger.open(self.pos().x(), self.geometry().bottom()) # self.pos().y() + self.height())
        self.activateWindow()
        
                
    def sync(self):
        for lbl, txt in self.calculator.currentDisplay().items():
            self.bridge.displayText(txt, lbl)
            
        if self.bridge.prefixed:
            self.bridge.prefixed = False
            QTimer(self).singleShot(2000, self.sync)
            
        print("SYNC")



if __name__ == '__main__':


    app = QApplication([])
 
    b1 = HP11cUI() 
    app.exec_() 