#The class song which is the data passed same for all teh three implementations
class Song:
    def __init__(self, song_ID:int|str, title:str, artist:str, album:str, duration:int):#define class of songs with its attributes and datatypes for the attributes
        self.song_ID = song_ID
        self.title = title
        self.artist = artist
        self.album = album
        self.duration = duration
    def __str__(self):
        return f"Song ID: {self.song_ID}, Title: {self.title}, Artist: {self.artist}, Album: {self.album}, Duration: {self.duration} seconds"
    #this method returns a string representation of the song object with its attributes formatted in a readable way other wise python will return the memory location of the object when we print the object

#Singly linkedlist implementation 
class Node:
    def __init__(self, song:Song, next=None):#using song:Song but not just song=None is to specify that song is an instance of a class called Song
        self.song = song
        self.next = next
    
class singly_linked_playlist:
    def __init__(self):
            self.head=None
            self.tail=None 
            self.current=None 
            self.size=0
    
    def valid_song(self, song:Song):
        if isinstance(song, Song)==False:
            print("Invalid song: please provide a 'Song' object.")
            return False
        if song.song_ID=="" or song.title=="" or song.artist=="" or song.album=="" or song.duration=="":
            print("Invalid song: a typical song object should have a valid id,title,artist,album and duration")
            return False
        if not isinstance(song.song_ID, (int, str)) or not isinstance(song.title, str) or not isinstance(song.artist, str) or not isinstance(song.album, str) or not isinstance(song.duration, int):
            print("Invalid song: a typical song object should have a valid id,title,artist,album and duration")
            return False
        if song.duration<=0:
            print("invalid song: duration must be positive")
            return False
        song_eg= self.head
        while song_eg:
            if song_eg.song.song_ID==song.song_ID:
                print("Invalid song: a song can only have a unique id")
                return False
            song_eg=song_eg.next
        return True
    
    def add_song(self, song:Song):
        if self.head==None:
            if self.valid_song(song):
                self.head=self.tail=Node(song)
                self.current=self.head
                self.size=1
                return
            print("Invalid song")
            return
        song_eg=self.head
        if self.valid_song(song):
            while song_eg.next:
                song_eg=song_eg.next
            song_eg.next=Node(song)
            self.tail=song_eg.next
            self.size+=1
            return
    
    def insert_song(self, position, song):
        if position<0 or position>self.size:
            return False
        if self.valid_song(song):
            if position==self.size:
                self.add_song(song)
                return
            if position==0:
                new_song=Node(song, next=self.head)
                self.head=new_song
                self.size+=1
                return
            default_position=0
            song_eg=self.head
            while song_eg:
                if default_position==position-1:#if we want to insert a song we should specify the next attribute of the previous one for that we should access the previous value
                    new_song=Node(song,next=song_eg.next)
                    song_eg.next=new_song
                    self.size+=1
                    return
                song_eg=song_eg.next
                default_position+=1
        return("invalid song")
    
    def remove_song(self, song_ID):
        if self.head==None:
            print("empty playlist!")
            return
        if self.head.song.song_ID==song_ID:
            if self.current==self.head:
                self.current=self.head.next
            self.head=self.head.next
            if self.head==None:
                self.tail=None
            self.size-=1
            return
        song_eg=self.head
        while song_eg.next:
            if song_eg.next.song.song_ID==song_ID:
                target=song_eg.next
                if self.current==target:
                    self.current = target.next if target.next else song_eg #"if target.next else song_eg" is there because when we remove a music, if the current pointer is pointing to the vlaue being removed, we want the current poiter to point the next value which is after it, but if there is no next value we want it to refer the previous one which in this case is song_eg
                song_eg.next=target.next
                if target==self.tail:
                    self.tail=song_eg
                self.size-=1
                return
            song_eg=song_eg.next
        print("Song not found!")

    
    def search_song(self, title):
        if self.head==None:
            print("empty playlist!")
            return []
        matches=[]
        song_eg=self.head
        while song_eg:
            if song_eg.song.title.lower()==title.lower():
                matches.append(song_eg.song)
            song_eg=song_eg.next
        return matches

    
    def current_song(self):
        if self.current==None:
            print("empty playlist!")
            return
        return self.current.song
    
    def next_song(self):
        if self.current==None:
            print("empty playlist!")
            return
        if self.current.next==None:
            print("End of playlist reached!")
            return self.current.song
        self.current=self.current.next
        return self.current.song
    
    def display_playlist(self):
        if self.head==None:
            print("empty playlist!")
            return ""
        song_eg=self.head
        output=""
        while song_eg:
            output+=str(song_eg.song)+"--->"+"\n"
            song_eg=song_eg.next
        return output
        
    def total_duration(self):
        if self.head==None:
            print("empty playlist!")
            return 0
        total_duration=0
        song_eg=self.head
        while song_eg:
            total_duration+=song_eg.song.duration
            song_eg=song_eg.next
        return total_duration
    
    def reverse_playlist(self):
        if self.head==None:
            print("empty playlist!")
            return
        if self.size==1:
            return self.head.song
        prev=None
        current=self.head
        old_head=self.head
        while current:
            next_song=current.next
            current.next=prev
            prev=current
            current=next_song
        self.head=prev
        self.tail=old_head#first do the next of the current to point the the current and the next of the next to point the next, doing this to all reverses the arrows then setting self.head=prev points to the last elemt that the prev is holding which we want as head

#Doubly linkedlist implementation
class DoublyNode:
    def __init__(self, song:Song, next=None,prev=None):
        self.song = song
        self.next = next
        self.prev=prev

class Doubly_linked_playlist:
    def __init__(self):
        self.head=None
        self.tail=None 
        self.size=0
        self.current=None
    def valid_song(self, song:Song):
        if isinstance(song, Song)==False:
            print("Invalid song: please provide a 'Song' object.")
            return False
        if song.song_ID=="" or song.title=="" or song.artist=="" or song.album=="" or song.duration=="":
            print("Invalid song: a typical song object should have a valid id,title,artist,album and duration")
            return False
        if not isinstance(song.song_ID, (int, str)) or not isinstance(song.title, str) or not isinstance(song.artist, str) or not isinstance(song.album, str) or not isinstance(song.duration, int):
            print("Invalid song: a typical song object should have a valid id,title,artist,album and duration")
            return False
        if song.duration<=0:
            print("Invalid song: duration must be positive")
            return False
        song_eg= self.head
        while song_eg:
            if song_eg.song.song_ID==song.song_ID:
                print("Invalid song: a song can only have a unique id")
                return False
            song_eg=song_eg.next
        return True
    
    def add_song(self, song:Song):
        if self.head==None:
            if self.valid_song(song):
                self.head=self.tail=DoublyNode(song)
                self.current=self.head
                self.size=1
                return
            print("Invalid song!")
            return
        song_eg=self.head
        if self.valid_song(song):
            while song_eg.next:
                song_eg=song_eg.next
            new_song=DoublyNode(song,next=None, prev=song_eg)
            song_eg.next=new_song
            self.tail=new_song
            self.size+=1
            return
    
    def insert_song(self, position, song):
        if position<0 or position>self.size:
            return False
        if self.valid_song(song):
            if position==self.size:
                self.add_song(song)
                return
            if position==0:
                new_song=DoublyNode(song, next=self.head, prev=None)
                self.head.prev=new_song
                self.head=new_song
                self.size+=1
                return
            default_position=0
            song_eg=self.head
            while song_eg:
                if default_position==position-1:#if we want to insert a song we should specify the next attribute of the previous one for that we should access the previous value
                    new_song=DoublyNode(song,next=song_eg.next,prev=song_eg)
                    if song_eg.next:
                        song_eg.next.prev=new_song
                    song_eg.next=new_song
                    self.size+=1
                    return
                song_eg=song_eg.next
                default_position+=1
        return("invalid song")
    
    def remove_song(self, song_ID):
        if self.head==None:
            print("empty playlist!")
            return
        if self.head.song.song_ID==song_ID:
            if self.current==self.head:
                self.current=self.head.next
            self.head=self.head.next
            if self.head==None:
                self.tail=None
            else:
                self.head.prev=None
            self.size-=1
            return
        song_eg=self.head
        while song_eg.next:
            if song_eg.next.song.song_ID==song_ID:
                target=song_eg.next
                if self.current==target:
                    self.current=target.next if target.next else song_eg #The same reason as the remove_song at singly linked list made us add this one as well
                song_eg.next=target.next
                if target.next:
                    target.next.prev=song_eg
                if target==self.tail:
                    self.tail=song_eg
                self.size-=1
                return
            song_eg=song_eg.next
        print("Song not found!")
    
    def search_song(self,title):
        if self.head==None:
            print("empty playlist!")
            return []
        matches=[]
        song_eg=self.head
        while song_eg:
            if song_eg.song.title.lower()==title.lower():
                matches.append(song_eg.song)
            song_eg=song_eg.next
        return matches
    
    def current_song(self):
        if self.current==None:
            print("empty playlist!")
            return
        return self.current.song
    
    def next_song(self) :
        if self.current==None:
            print("empty playlist!")
            return
        if self.current.next==None:
            print("End of playlist reached!")
            return self.current.song
        self.current=self.current.next
        return self.current.song
    
    def previous_song(self):
        if self.current==None:
            print("empty playlist!")
            return
        if self.current.prev==None:
            print("Start of playlist reached!")
            return self.current.song
        self.current=self.current.prev
        return self.current.song
    
    def display_playlist(self):
        if self.head==None:
            print("empty playlist!")
            return ""
        song_eg=self.head
        output=""
        while song_eg:
            output+=str(song_eg.song)+ "<--->"+"\n"#"\n" is optional, I added it since the songs may be longer than other data types, they amy need more space so that to make the code cleaner...
            song_eg=song_eg.next
        return output
    
    def total_duration(self):
        if self.head==None:
            print("empty playlist!")
            return 0
        total_duration=0
        song_eg=self.head
        while song_eg:
            total_duration +=song_eg.song.duration
            song_eg=song_eg.next
        return total_duration
    
    def reverse_playlist(self):
        if self.head==None:
            print("empty playlist!")
            return
        if self.size==1:
            return self.head.song
        prev=None
        current=self.head
        old_head=self.head
        while current:
            next_song=current.next
            current.next=prev
            current.prev=next_song
            prev=current
            current=next_song
        self.head=prev
        self.tail=old_head
        
#since Circular linked list has no additional attributes as Doubly linkedlist do, we can use the same Node as we used for the singly linked list, so there is no need to create another node
        
class circular_linked_playlist:
    def __init__(self):
        self.head=None
        self.tail=None
        self.size=0
        self.current=None
        
    def valid_song(self, song:Song):
        if isinstance(song, Song)==False:
            print("Invalid song: please provide a 'Song' object.")
            return False
        if song.song_ID=="" or song.title=="" or song.artist=="" or song.album=="" or song.duration=="":
            print("Invalid song: a typical song object should have a valid id,title,artist,album and duration")
            return False
        if not isinstance(song.song_ID, (int, str)) or not isinstance(song.title, str) or not isinstance(song.artist, str) or not isinstance(song.album, str) or not isinstance(song.duration, int):
            print("Invalid song: a typical song object should have a valid id,title,artist,album and duration")
            return False
        if song.duration<=0:
            print("invalid song: duration must be positive")
            return False
        if self.head==None:
            return True
        song_eg= self.head
        while song_eg:#to show that it never becomes false, unless there is a break statement, we can do while True: but it works same way as this one
            if song_eg.song.song_ID==song.song_ID:
                print("Invalid song: a song can only have a unique id")
                return False
            song_eg=song_eg.next
            if song_eg==self.head:
                break#to avoid infinite loop since it is circular loop it may continue to go since there is no node whose  next valueis none
        return True
    
    def add_song(self,song:Song):
        if self.head==None:
            if self.valid_song(song):
                self.head=self.tail=Node(song)
                self.tail.next=self.head
                self.current=self.head
                self.size=1 
                return
            print("invalid song")
            return  
        song_eg=self.head 
        if self.valid_song(song):
            while song_eg.next != self.head:
                song_eg=song_eg.next
            new_song=Node(song, next=self.head)
            song_eg.next=new_song
            self.tail=new_song
            self.size += 1
            return
    
    def insert_song(self, position, song):
        if position<0 or position>self.size:
            return False
        if self.valid_song(song):
            if position==self.size:
                self.add_song(song)
                return
            if position==0:
                new_song=Node(song, next=self.head)
                self.head=new_song
                self.tail.next=self.head
                self.size+=1
                return
            default_position=0
            song_eg=self.head
            while song_eg:#we can while true: right here as well for the same reason we would have done at the add_song method
                if default_position==position-1:#if we want to insert a song we should specify the next attribute of the previous one for that we should access the previous value
                    new_song=Node(song,next=song_eg.next)
                    song_eg.next=new_song
                    self.size+=1
                    return
                song_eg=song_eg.next
                default_position+=1
                if song_eg==self.head:
                    break
        return("invalid song")
    
    def remove_song(self, song_ID):
        if self.head==None:
            print("empty playlist!")
            return
        if self.head.song.song_ID==song_ID:
            if self.size==1:
                self.head=None
                self.tail=None 
                self.current=None 
                self.size=0
                return
            if self.current==self.head:
                self.current=self.head.next
            self.head=self.head.next
            self.tail.next=self.head
            self.size -=1
            return
        song_eg=self.head
        while song_eg.next!=self.head:
            if song_eg.next.song.song_ID==song_ID:
                target=song_eg.next
                if self.current==target:
                    self.current = target.next if target.next else song_eg #The same reason as the remove_song at singly linked list made us add this one as well
                song_eg.next=target.next
                if target==self.tail:
                    self.tail=song_eg
                    self.tail.next=self.head
                self.size-=1
                return
            song_eg=song_eg.next
        print("Song not found!")
        
    def search_song(self, title):
        if self.head==None:
            print("empty playlist!")
            return []
        matches=[]
        song_eg=self.head
        while song_eg:#would do while true:
            if song_eg.song.title.lower()==title.lower():
                matches.append(song_eg.song)
            song_eg=song_eg.next
            if song_eg==self.head:
                break
        return matches

    
    def current_song(self):
        if self.current==None:
            print("empty playlist!")
            return
        return self.current.song
    
    def next_song(self):
        if self.current==None:
            print("empty playlist!")
            return
        self.current=self.current.next
        return self.current.song
    
    def display_playlist(self):
        if self.head==None:
            print("empty playlist!")
            return ""
        song_eg=self.head
        output=""
        while song_eg:#can do while True:
            output+=str(song_eg.song)+"--->"+"\n"
            song_eg=song_eg.next
            if song_eg==self.head:
                break
        return output
        
    def total_duration(self):
        if self.head==None:
            print("empty playlist!")
            return 0
        total_duration=0
        song_eg=self.head
        while song_eg:#while True
            total_duration+=song_eg.song.duration
            song_eg=song_eg.next
            if song_eg==self.head:
                break
        return total_duration
    
    def reverse_playlist(self):
        if self.head==None:
            print("empty playlist!")
            return
        if self.size==1:
            return self.head.song
        prev=self.tail#didnt do prev=None like other cases cause we want the old head(new tail) to point to the tail(new head)
        current=self.head
        old_head=self.head
        while current:#while True:
            next_song=current.next
            current.next=prev
            prev=current
            current=next_song
            if current==old_head:
                break
        self.head=prev
        self.tail=old_head
        self.tail.next=self.head                       
            
            