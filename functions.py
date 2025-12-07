import json

class ver:
    def not_empthy(_list):
        if not _list:
            print("There are not books added\n")
            return False
        else:
            return True
    
    def search(_list,key,value):
        for i in range(len(_list)):
            if _list[i][key] == value:
                return True, i
        return False, "There are not matches, enter a valid value\n"
    
class books:
    def add(_list,title,author,year):
        _list.append({"title":title,"author":author,"year":year,"status":"to-read"})
        print("Sucessfully added\n")
    
    def find(_list,i):
        print(f"Title: {_list[i]["title"]} | Author: {_list[i]["author"]} | Year of publication: {_list[i]["year"]} | Status: {_list[i]["status"]}")

    def update_status(_list,i):
        _list[i]["status"] = "readed"
        print("Sucessfully changed\n")

    def remove(_list,i):
        _list.pop(i)
        print("Sucessfully removed\n")

class json_imple:
    def write(file, _list):
        with open(file, "w") as writer:
           json.dump(_list, writer)
    
    def read(file):
        with open(file, "r") as reader:
            json_reader = json.load(reader)
            return json_reader