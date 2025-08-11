from configparser import ConfigParser

def read_config(section,key):
     config = ConfigParser()
     config.read(".\\ConfigurationData\\conf.ini")
     try:
          return config.get(section,key)
     except Exception as error:
          print(f"Unable to locate file: {error}")




#print(read_config("basic info","browser"))
#./../ConfigurationData/conf.ini


