import sys
import http.client
class App:
    def __init__(self):
        try:
            print("Checking {0}".format(sys.argv[1])) 
            self.isValid = True;
            if "http://" in sys.argv[1]:
                sys.argv[1] = sys.argv[1].replace("http://", "")
            if "https://" in sys.argv[1]:
                sys.argv[1] = sys.argv[1].replace("https://", "")
            self.url = sys.argv[1]
        except:
            print("Error!")
            print("use python app.py [url]")   
        
    def check(self):
        connection = http.client.HTTPConnection(self.url)
        try:
            connection.request("GET", "/")
        except:
            return None;
        self.result = connection.getresponse()
        return self.result
        
app = App()
if(app.isValid):
    res = app.check()
    if(res == None):
        print("Server tidak ada")
    else:
        print("Response: {0} ".format(res.status))
   
