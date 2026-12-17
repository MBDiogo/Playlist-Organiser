def add_song(playlist):
   while True:  
      x=[]
      add_song=input("What is song name?_____")
    
      if len(add_song)<15 and add_song.strip():
       playlist.append((add_song.strip()))
       print(f"'{add_song.strip()}' added to playlist!") 
    
       break
      else:
        print("Too Many characters/Type Something")
        continue

def delete_by_name(playlist):
  delete_song=input("What is song name?_____")
  if delete_song in playlist:
    playlist.remove(delete_song)
    print(f"{delete_song} removed from playlist.")
  else:
    print("!!!SONG IS NOT IN PLAYLIST!!!")

def delete_by_number(playlist):
  while True:
   try:
     
    delete=input("What is the song position?")
    delete_ok=int(delete)-1
    if delete_ok>=0:

     print(f"{playlist[delete_ok]} removed!")
     del playlist[delete_ok]
     break
    else:
      print("Invalid position")

   except IndexError:
     print("No song in this position!")  
     break 

   except ValueError:
     print("!Numbers only!")

def sort(playlist):
     
   if len(playlist):
    playlist.sort(key=str.lower)
    
    print(",".join(playlist)) 
    
   else:
     print("empty list")
     
   

def show_first(playlist):
  if len(playlist):
    print(playlist[0])
  else:
    print("Empty playlist.")  

def show_all(playlist ):
  x=0
  if len(playlist):
    for i in playlist:
      x+=1
      print(f"{x}." ,i)
  else:
    print("Empty playlist!")          
     
def playlist_manager():
   playlist=[]
   print("🎹🎹🎹"*9,"!^-^PLAYLIST ORGANISER^-^!","🎹🎹🎹"*9)  
   print("///"*9,"MENU","///"*9) 
   while True:
    try:
     option=input("PICK AN OPTION:  "
                "1.Add song.  " 
                "2.Remove by name.  "
                "3.Delete by number.  "
                "4.Sort 'A-Z'.  "
                "5.Show first .   "
                "6.Show all.  "
                "0.Quit.________  ")
     good_option=float(option)
     if good_option==1:
      add_song(playlist)

     elif good_option==2:
      delete_by_name(playlist)

     elif good_option==3: 
      delete_by_number(playlist)

     elif good_option==4:
      sort(playlist)

     elif good_option==5:
      show_first(playlist)

     elif good_option==6:
       show_all(playlist)

     elif good_option==0:
       print("Goodbye")
       break

     else:
       print("Choose from 0-6 please.") 
       
    except ValueError:
      print("Choose from 0-6 only!")  

playlist_manager()   