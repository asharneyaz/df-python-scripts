import os, sys, datetime, pytz, time, pyfiglet, json

#CLEARING THE SCREEN
os.system('cls')

file_from_path=input("Please enter the location where your Google Chrome Bookmarks file exist: ")

#Open the Chrome Bookmarks file in read mode with UTF-8 encoding
with open(file_from_path, "r", encoding="utf-8") as file:
    bookmarks_data = json.load(file)

#Print top-level metadata

#Print metadata from the file: the checksum value used by Chrome for integrity verification
print(f"The checksum of the Google Chrome Bookmark file is: {bookmarks_data.get('checksum')}") 

#Print the version of the bookmark format (usually 1)
print(f"The version of the Google Chrome Bookmark file is: {bookmarks_data.get('version')}") 

#Print a blank line for spacing
print()

#Extract the main 'roots' section, which contains the top-level bookmark folders
roots = bookmarks_data["roots"]

#Create an empty list to hold all bookmark/folder entries we need to process
items_to_visit = []

#items_to_visit is just a list used to keep track of all items we need to visit — it includes both:
#1. Bookmarks (with "type": "url")
#2. Folders (with "type": "folder" and possible "children")
#Think of items_to_visit as our "to-do list" of items still left to look at. We keep adding items (children of folders) to this list until we've gone through everything.


#Loop through each top-level folder under 'roots' (e.g., 'bookmark_bar', 'other', 'synced') -> We just want to target the children sub-values. If other or synced key do not have any children it will not take the elements of these keys (synced or other).
for val in roots.values():
    if 'children' in val: #This val is again a nested dictionary.
        items_to_visit.extend(val['children'])
        #print(items_to_visit)


# Print a visual separator line for output clarity
print("#" * 150)
print()
print("Showing all bookmarks' information:\n")


#print(f"The tools will traverse {len(items_to_visit)} items and fetch the elements for analysis purposes. These elements are listed below\n")

def convert_time(winfiletime):
    # FILETIME starts from Jan 1, 1601
    windows_epoch = datetime.datetime(1601, 1, 1,tzinfo=datetime.timezone.utc)
    try:
        wintime_int = int(winfiletime)
        #Convert 100-ns units to seconds
        utc_time = windows_epoch + datetime.timedelta(microseconds=wintime_int)
            
        est_offset = datetime.timedelta(hours=-4)
        est_timezone = datetime.timezone(est_offset)
        est_time = utc_time.astimezone(est_timezone)
                        
        utc_str = utc_time.strftime("%Y-%m-%d %H:%M:%S UTC+00:00")
        est_str = est_time.strftime("%Y-%m-%d %H:%M:%S UTC-04:00")
            
        return f"{utc_str} | {est_str}"
    except:
        return "Invalid timestamp"

#Keep processing items_to_visit until there are none left
while items_to_visit:   #NOT USING THIS ANYMORE -> while len(items_to_visit) > 0:
    
    #Explanation: Here the item variable below is a dictionary. We remove the last item from the list (LIFO — stack behavior).
    #NOTE: item = nodes.pop() -> makes item as a dictionary by popping out items from nodes list. 
    #Suppose:
    #nodes = [
    #{"type": "url", "name": "Google", "url": "https://www.google.com"},
    #{"type": "folder", "name": "Work", "children": [...]}
    #item = nodes.pop()
    #item is {"type": "folder", "name": "Work", "children": [...]}
    #nodes now contains: [{"type": "url", "name": "Google", "url": "https://www.google.com"}]
    
    item = items_to_visit.pop() #REMEMEBER: Here the item variable is a dictionary.
    

    # If the item is a bookmark (has type "url"), print its name, URL, and date added.
    if "type" in item and item.get("type") == "url":
        date_winfiletime=item.get('date_added', '(Default:no date)')
        readable_time = convert_time(date_winfiletime) 
        
        print(f"The name of the bookmark: {item.get('name', '(Default:no name)')} | Its URL: {item['url']}")
        print(f"Bookmark added on: {readable_time}")
        #print(f"The Windows FILETIME timestamp on which the bookmark was added to the Google Chrome Bookmar Bar: {item.get('date_added', '(Default:no date)')}")
        print()
        
    # If the item is a folder (type "folder"), print its name and explore its children
    elif "type" in item and item.get("type") == "folder":
        date_winfiletime=item.get('date_added', '(Default:no date)')
        readable_time = convert_time(date_winfiletime) 
        print("*"*100)
        print(f"Created folder name: {item.get('name', '(Default:no folder name)')}")  # Print the folder name
        print(f"Folder created on: {readable_time}")
        #print(f"The Windows FILETIME timestamp on which the bookmark folder was added to the Google Chrome Bookmar Bar: {item.get('date_added', '(Default:no date)')}")
           
        if "children" in item:
            items_to_visit.extend(item["children"])