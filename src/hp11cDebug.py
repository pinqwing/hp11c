from pathlib import Path

from PyQt5.Qt import *  # @UnusedWildImport
from PyQt5.QtWebEngineWidgets import QWebEngineView, QWebEngineSettings

template = """<html><head><style>
body {{
  overflow: hidden; /* Hide scrollbars */
}}
table, th, td {{
  border: 1px solid gray;
  border-collapse: collapse;
  padding: 5px;
}}</style></head>
<body>
    <table width="100%">
        {content}
    </table>
</body></html>

"""


class HP11cDebugView(QWebEngineView):
    def __init__(self, calculator):
        super().__init__()
        self.calculator = calculator
        self.setFixedSize(QSize(660, 350))
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint)
        
    def open(self, x, y):
        self.move(x, y)
        self.show()
        self.sync()


    def __sync(self):
        getter = lambda attr: (attr, getattr(self.calculator, attr, "???"))
        n_v    = [getter(n) for n in "tzyx"] 
        getter = lambda i: (f"reg{i}", self.calculator.memory[i])
        n_v.extend([getter(i) for i in range(20)])
        rows   = [f"\n<tr><td><b>{name}</b></td><td>{value}</td></tr>" for name, value in n_v]
        html   = template.format(content = ''.join(rows))
        self.setHtml(html)        
        
        
    def sync(self):
        rows     = []
        register = "<td class='cellReg'>R<sub>{index}</sub>: <span class='value'>{value}</span></td>"
        stdFmt   = "<td class='cellStd'>{caption}:           <span class='value'>{value}</span></td>"
        stdReg   = list("tzyx") + ["_lastX"]
        getter   = lambda attr: getattr(self.calculator, attr, "")
        for i in range(10):
            j    = i + 10
            std  = stdReg.pop(0) if stdReg else "" 
            cols = [
                stdFmt.format(caption = std, value = getter(std)),
                register.format(index = i, value = self.calculator.memory[i]),
                register.format(index = j, value = self.calculator.memory[j]),
                ]
            rows.append("<tr>{0}</tr>".format('\n'.join(cols)))
        
        html   = template.format(content = '\n'.join(rows))
        self.setHtml(html)        
        
        
if __name__ == '__main__':
    from engine.calculator import HP11C


    app = QApplication([])
 
    b1 = HP11cDebugView(HP11C())
    b1.sync()
    b1.show() 
    app.exec_()         