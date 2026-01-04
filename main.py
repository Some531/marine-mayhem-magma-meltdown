#Water Rising Game
#Swornim Khatiwada
#24/03/23-???

#This code shows a working menu using key presses and mouse clicks.
#Each menu option/function requires it's own game loop. The game menu
#option currently run is determined via that main game loop and a variable
#called menuSelect.
import pygame as pg
import time

# Define some colors

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 153, 51)
RED = (240,28,36)
BLUE = (0,191,255)
pg.init()
 
# Set the width and height of the screen [width, height]
w_width = 1300
w_height = 866
size = (w_width, w_height)
screen = pg.display.set_mode(size)

#Fonts
menu_options_font = pg.font.SysFont('Calibri', 65, True, False)
info_font = pg.font.SysFont('Calibri', 28, True, False)
narrate_font = pg.font.SysFont('Calibri', 36, True, False)
title_font = pg.font.SysFont('Calibri', 80, True, False)
score_font = pg.font.SysFont('Calibri', 110, True, False)
level_font = pg.font.SysFont('Calibri', 150, True, False)
mid_font = pg.font.SysFont('Calibri', 56, True, False)

clock = pg.time.Clock()

#Sprites

menu_ocean = pg.transform.scale((pg.image.load("menu_ocean2.jpeg")), (1300,866))
title1 = pg.transform.scale((pg.image.load("ft1.png")), (1092,131))
title2 = pg.transform.scale((pg.image.load("ft2.png")), (1147,136))
button = pg.image.load("button.png")
big_button = pg.transform.scale(button,(520,154))
wave = pg.transform.scale((pg.image.load("wave.png")),(2000,1233))
lockIMG = pg.image.load("lock.jpg")
lock = pg.transform.scale(lockIMG, (150,150))
tickIMG = pg.image.load("tick.jpg")
tick = pg.transform.scale(tickIMG, (150,150))
need_key = pg.transform.scale((pg.image.load("need_key.jpg")), (550,412))
informationimg = pg.transform.scale((pg.image.load("information.png")),(1159, 660))
underwaternarrate = pg.image.load("narrate background.jpeg")
lab1= pg.transform.scale((pg.image.load("lab1.jpeg")), (1540,866))
playersit = pg.transform.scale((pg.image.load("playersit.png")),(305,260))
brken_glass = pg.image.load("broken_glass.png")
p1run = pg.image.load("player1run.png")
p1stand = pg.image.load("player1stand.png")
w_room = pg.transform.scale((pg.image.load("white_room.jpeg")), (1350,843))
bigp1stand = pg.transform.scale(p1stand, (540,583))
conv_belt = pg.transform.scale((pg.image.load("conv_belt.png")),(230,38))
key = pg.transform.scale((pg.image.load("key.png")),(40,40))
cage = pg.transform.scale((pg.image.load("cage.png")),(200,200))
wetsuit = pg.transform.scale((pg.image.load("wet_suit.png")),(127,142))
rubbish = pg.transform.scale((pg.image.load("rubbish.png")),(70,44))
waveupIMG = pg.transform.scale((pg.image.load("waveup.png")),(1450,1026))
hole = pg.image.load("hole.png")
player_swim = pg.image.load("player_swim.png")
player_swim = pg.transform.scale(player_swim,(166,60))
player_swim = pg.transform.flip(player_swim, True, False)
oilIMG = pg.transform.scale((pg.image.load("oil.png")), (143,98))
bglast = pg.transform.scale((pg.image.load("final_bg.webp")), (1400, 800))
reactor = pg.image.load("reactor.png")
b_utton = pg.transform.scale((pg.image.load("b_utton.png")), (50,50))
ocean_boil = pg.transform.scale((pg.image.load("ocean_boil.jpeg")), (960,543))
safe_ocean = pg.transform.scale((pg.image.load("safe_ocean.webp")), (320,192))
canIMG = pg.transform.scale((pg.image.load("can.png")), (426,472))

#Sounds
#wave_sfx = pg.mixer.Sound("waves.mp3")

keyinv = ["narrate"]

objects = []
platforms = []
gamekey = []
gear = []
cages = []
rubbishlist = []
wavelist = []
oils = []
buttons = []
total_time = 0

logged_in = False

pg.display.set_caption("Marine Mayhem: Magma Meltdown")

player_input = {"left": False, "right": False, "up": False, "down": False}

def clear_list():
    objects.clear()
    platforms.clear()
    gear.clear()
    wavelist.clear()
    rubbishlist.clear()
    cages.clear()
    oils.clear()

class Object(pg.sprite.Sprite): #object class suitable for all bjects in the game, uses built in python class for imported features
    def __init__(self, x, y, width, height, image):
        self.x = x 
        self.y = y
        self.width = width
        self.height = height
        self.image = image
        self.velocity = [0, 0]
        self.collider = [width, height]
        #defined variables, velocity works hand in hand with speed, as a direction whereas speed is the magnitude.

        objects.append(self)
        #added to a list to be easily deleted if required
       
    def kill(self):
        pg.sprite.Sprite.kill(self)

    def draw(self):
        screen.blit(self.image, (self.x, self.y))

    def update(self):
        self.x += self.velocity[0]
        self.y += self.velocity[1]
        #the simple velocity matrix is seperated for up/down, left/right
        self.draw()
    def get_center(self):
        return self.x + self.width / 2, self.y + self.height / 2
        #returns the centre point of the code. handy when working with collisions without colliderect()

class Player(Object):
    def __init__(self, x, y, width, height, speed):
        super().__init__(x, y, width, height, None)
        self.speed = speed
        self.direction = 0
        self.flipX = False
        self.currento = 400
        self.currenth = 400
        self.maxh = 413
        self.hbarlength = 430
        self.hratio = self.maxh / self.hbarlength
        self.rect = pg.Rect(self.x, self.y, self.width, self.height)
        self.gravity = 0.2
        self.jump_power = -3.9
        self.jump_count = 0
        self.max_jump_count = 1
        self.is_jumping = False
        #plenty of variables that will be explored in relevant sections.

    def basich(self):
        pg.draw.rect(screen, WHITE, (825,55, 413, 35), (3))        
        pg.draw.rect(screen, RED, (832,62, self.currenth, 21))
        text1 = narrate_font.render("Health:", True, WHITE)
        screen.blit(text1,(700,50))
        #connected to the player, as it appears alongside the player to show their health
    def basico(self):
        pg.draw.rect(screen, WHITE, (255,55, 413, 35), (3))        
        pg.draw.rect(screen, BLUE, (262,62, self.currento, 21))
        text2 = narrate_font.render("Oxygen:", True, WHITE)
        screen.blit(text2,(95,50))
        #same as above, with oxygen though

    def change_direction(self):
        if self.velocity[0] < 0:
            self.flipX = True
        elif self.velocity[0] > 0:
            self.flipX = False
        #code allowing for a flipped image of the player based on their direction (which way they face)
        #if their velocity is positive, they face right, vice versa

    def runningornot(self):
        if self.velocity[0] == 0:
            image = p1stand
        else:
            image = p1run
        return image
        #if the player is not moving left or right, standing image is used, otherwise running image is used.

    def jump(self):
        if self.jump_count < self.max_jump_count:
            if self.jump_count == 0:
                self.velocity[1] = self.jump_power
            else:
                self.velocity[1] = self.jump_power * 0.8
            self.jump_count += 1
            self.is_jumping = True
        #a bit of redundant code because original plans for a double-jump system, but works regardless.

    def draw(self):
        self.change_direction()
        self.basich()
        self.basico()
        image = self.runningornot()
        #imports the previous subroutines from this class
       
        image = pg.transform.flip(image, self.flipX, False)
        screen.blit(image, (self.x-30, self.y+10))
        #prints an image shifted slightly for sprite collision accuracy

    def handle_collisions(self, platforms):
        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.rect.bottom > platform.rect.top and (self.rect.bottom < platform.rect.top+137):
                    if self.velocity[1] >= 0:
                        self.y = platform.rect.top - (self.height - 2.5)
                        self.jump_count = 0
                        self.velocity[1] = 0
                        self.gravity = 0.2
                        self.is_jumping = False
        #allows for a collision between the player and the top of a platform.
    def update(self):
        if self.x >1210:
            self.x -= 4
        elif self.x <=-17:
            self.x += 4
        #adds boundary preventing player from going off the screen left and right
        self.handle_collisions(platforms)
        #imports previously established subroutine

        self.velocity[1] += self.gravity
        #adds gravity to the direction of y (going down)

        if player_input["up"]:
            self.jump()
            #runs the jump subroutine upon the up button being clicked

        self.velocity[0] = player_input["right"] - player_input["left"]
        #direction is established by the positive (right) taking away the negative (left). 
        #both at once cancels out

        if self.y > 580:
            self.jump_count = 0
            self.velocity[1] *= 0.6
            self.y = 580
            self.is_jumping = False
        elif self.y <= 0:
            self.y = 0
        #boundaries for y coord

        self.x += self.velocity[0] * self.speed
        self.y += self.velocity[1] * self.speed
        self.rect = pg.Rect(self.x+10, self.y, self.width, self.height)

        self.draw()

class Player_underwater(Object):
    def __init__(self, x, y, width, height, speed):
        super().__init__(x, y, width, height, None)
        self.speed = speed
        self.direction = 0
        self.flipX = False
        self.currenth = 800
        self.maxh = 813
        self.hbarlength = 430
        self.hratio = self.maxh / self.hbarlength
        self.rect = pg.Rect(self.x, self.y, self.width, self.height)

    def basich(self):
        pg.draw.rect(screen, WHITE, (225,55, self.maxh, 35), (3))        
        pg.draw.rect(screen, RED, (232,62, self.currenth, 21))
        text1 = narrate_font.render("Health:", True, WHITE)
        screen.blit(text1,(80,50))

    def change_direction(self):
        if self.velocity[0] < 0:
            self.direction = 1
            self.flipX = True
        elif self.velocity[0] > 0:
            self.direction = 1
            self.flipX = False
        elif self.velocity[1] > 0:
            self.direction = 0
        elif self.velocity[1] < 0:
            self.direction = 2

    def draw(self):
        self.change_direction()
        self.basich()

        image = player_swim

        image = pg.transform.flip(image, self.flipX, False)
        screen.blit(image, (self.x, self.y))

    def update(self):
        if self.x >1125:
            self.x -= 4
        elif self.x <=0:
            self.x += 4
        elif self.y <=100:
            self.y += 5
        if self.y > 788:
            self.y -= 1
            if player_input["down"]:
                player_input["down"] = False
        else:
            self.y+=1

        self.velocity[0] = player_input["right"] - player_input["left"]
        self.velocity[1] = player_input["down"] - player_input["up"]


        self.x += self.velocity[0] * self.speed
        self.y += self.velocity[1] * self.speed
        self.draw()

class Platform(Object):
    def __init__(self, x, y, width, height, image):
        super().__init__(x, y, width, height, image)
        self.rect = pg.Rect(self.x,self.y, self.width, self.height)
        self.image = image
        platforms.append(self)

    def update(self):
        image = self.image
        screen.blit(image, (self.x, self.y))
    #same format for all of the objects, ensuring that the object 
    #is saved to a specific list for collision with player

class keyobj(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        gamekey.append(self)
       
    def draw(self):
        screen.blit(key,(self.x, self.y))

    def update(self):
        self.draw()
        
class cageobj(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        cages.append(self)
       
    def draw(self):
        screen.blit(cage,(self.x, self.y))

    def update(self):
        self.draw()       

class gearobj(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        gear.append(self)
       
    def draw(self):
        screen.blit(wetsuit,(self.x, self.y))

    def update(self):
        self.draw()
        
class rubbishobj(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        rubbishlist.append(self)

    def draw(self):
        screen.blit(rubbish,(self.x, self.y))

    def update(self):
        self.draw()
        
class holeobj(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)

    def draw(self):
        screen.blit(hole,(self.x, self.y))

    def update(self):
        self.draw()
        
class waveup(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        wavelist.append(self)
       
    def draw(self):
        screen.blit(waveupIMG,(self.x, self.y))

    def rise(self):
        if self.y >=40:
            self.y-=1.2

    def update(self):
        self.rise()
        self.draw()

class oil(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        oils.append(self)

    def draw(self):
        screen.blit(oilIMG,(self.x, self.y))

    def update(self):
        self.draw()

class buttonobj(Object):
    def __init__(self, x, y, width, height):
        super().__init__(x, y, width, height, None)
        buttons.append(self)
       
    def draw(self):
        screen.blit(b_utton,(self.x, self.y))

    def update(self):
        self.draw()       

def check_collisions(obj1, obj2):
    x1, y1 = obj1.get_center()
    x2, y2 = obj2.get_center()
    if x1 + obj1.collider[0] / 2 > x2 - obj2.collider[0] / 2 and x1 - obj1.collider[0] / 2 < x2 + obj2.collider[0] / 2:
        return y1 + obj1.collider[1] / 2 > y2 - obj2.collider[1] / 2 and y1 - obj1.collider[1] / 2 < y2 + obj2.collider[1] / 2
    return False

def check_input(key, value):
    if key == pg.K_a:
        player_input["left"] = value
    elif key == pg.K_d:
        player_input["right"] = value
    elif key == pg.K_w:
        player_input["up"] = value
    elif key == pg.K_s:
        player_input["down"] = value

def mainMenu(): #simple menu system with both keys and mouse button collision for adaptability
    global menuSelect

    menu = True
    transition = False
    while menu:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_BACKSPACE: 
                    pg.quit()
                    quit()
                if event.key == pg.K_3:
                    transition = True
                    menuSelect = 2
                if event.key == pg.K_2:
                    transition = True
                    menuSelect = 1
                if event.key == pg.K_1:
                    transition = True
                    menuSelect = 3
                if event.key == pg.K_4:
                    transition = True
                    menuSelect = 4
                if event.key == pg.K_5:
                    pg.quit()
                    quit()
                if event.key == pg.K_o:
                    transition = True
                    menuSelect = 6
                if event.key == pg.K_i:
                    transition = True
                    menuSelect = 12
                if event.key == pg.K_p:
                    transition = True
                    menuSelect = 7
                if event.key == pg.K_l:
                    transition = True
                    menuSelect = 8
                #plenty of shortcuts known to the programmer, 
                #to quickly check different menu screens during 
                #process of adding/fixing code for correct output ensural

            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if playrect.collidepoint(pos):
                        transition = True
                        menuSelect = 3
                    if inforect.collidepoint(pos):
                        transition = True
                        menuSelect = 1
                    if creditrect.collidepoint(pos):
                        transition = True
                        menuSelect = 2
                    if donaterect.collidepoint(pos):
                        transition = True
                        menuSelect = 4
                    if exitrect.collidepoint(pos):
                        pg.quit()
                        quit()
            #self explanitory, opens that menu screen

        screen.blit(menu_ocean, (0,0))
        #shows background 

        #Game menu rectangles
        playrect = pg.Rect(40,290,520,154)
        inforect = pg.Rect(40,455,350,100)
        creditrect = pg.Rect(40,560,350,100)
        donaterect = pg.Rect(40,665,350,100)
        exitrect = pg.Rect(40,770,350,100)
        #Game menu text
        text = mid_font.render("PLAY", True, WHITE)
        text2 = narrate_font.render("INFORMATION", True, WHITE)
        text3 = narrate_font.render("SIGN UP/ LOG IN", True, WHITE)
        text4 = narrate_font.render("DONATE", True, WHITE)
        text5 = narrate_font.render("EXIT", True, WHITE)
        #update screen
        screen.blit(big_button,(40,290))
        screen.blit(button,(40,455))
        screen.blit(button,(40,560))
        screen.blit(button,(40,665))
        screen.blit(button,(40,770))
        #cool looking buttons before text on top of them
        screen.blit(title1, (120,155))
        screen.blit(title2, (85,35))
        screen.blit(text, [230, 340])
        screen.blit(text2, [95, 490])
        screen.blit(text3, [60, 590])
        screen.blit(text4, [140, 695])
        screen.blit(text5, [170, 800])

        if transition == True:
            #wave_sfx.play()
            ycoord =-1000 
            timergoing= True
##            pushback1=False
##            deny1 = False
##            pushback2=False
##            deny2 = False
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    menu = False
                    #pg.mixer.stop()
##                if ycoord>=-700 and deny1 == False:
##                    pushback1 = True
##                    while pushback1:
##                        ycoord-=15
##                        if ycoord <=-850:
##                            pushback1= False
##                            deny1=True
##                if ycoord>=-300 and deny2 == False:
##                    pushback2 = True
##                    while pushback2:
##                        ycoord-=15
##                        if ycoord <=-450:
##                            pushback2= False
##                            deny2=True
                screen.blit(wave,(0,ycoord))
                pg.display.flip()
            #a wave starts at top of the screen falls and ends, switching screens.
            #lots of blitted out code for a music system, it worked but was annoying to listen so removed
            #all other sections have this, should've made into function
        pg.display.flip()
 
        # --- Limit to 60 frames per second
        clock.tick(60)

def level_select():
    global menuSelect
    clear_list()
    #function that deletes all objects (class) in a few lists to reset
    u_need_key = 0
    transition = False
    selectmenu = True

    while selectmenu:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if back_rect.collidepoint(pos):
                        transition = True
                        menuSelect = 0
                    if lvl_one_rect.collidepoint(pos):
                        if "narrate" in keyinv:
                            transition = True
                            menuSelect = 10
                        else:
                            transition = True
                            menuSelect = 5
                    if lvl_two_rect.collidepoint(pos):
                        if "onedone" in keyinv:
                            transition = True
                            menuSelect = 6
                        else:
                            u_need_key = 1
                    if lvl_three_rect.collidepoint(pos):
                        if "twodone" in keyinv:
                            transition = True
                            menuSelect = 7
                        else:
                            u_need_key = 1

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_BACKSPACE:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_1:
                    transition = True
                    menuSelect = 10                    
                if event.key == pg.K_q:
                    pg.quit()
                    quit()

        screen.blit(menu_ocean, (0,0))
        pg.draw.rect(screen, BLACK, [280,525,225,225])
        pg.draw.rect(screen, BLACK, [530,525,225,225])
        pg.draw.rect(screen, BLACK, [780,525,225,225])
        pg.draw.rect(screen, BLACK, [420,220,460,270])
        pg.draw.rect(screen, WHITE, [420,220,460,270],(5))
        title_text = title_font.render("Level Selection", True, BLACK)
        text = level_font.render("1", True, WHITE)
        text1 = level_font.render("2", True, WHITE)
        text2 = level_font.render("3", True, WHITE)
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        text3 = narrate_font.render("BACK", True, WHITE)
        screen.blit(text3, [34,42])
        instructions = narrate_font.render("Instructions:", True, WHITE)
        instructions2 = info_font.render("Use WAD keys to move around.", True, WHITE)
        instructions3 = info_font.render("Follow the task that is set.", True, WHITE)
        instructions4 = info_font.render("Use a key to open cage.", True, WHITE)
        instructions5 = info_font.render("Be grateful this is just a game.", True, WHITE)
        instructions6 = info_font.render("Don't run out of time.", True, WHITE)    
        instructions7 = info_font.render("And most importantly, have fun!", True, WHITE)    
        screen.blit(title_text, [347,55])
        screen.blit(text, [345,555])      
        screen.blit(text1, [595,555])
        screen.blit(text2, [845,555])      
        screen.blit(instructions, [555,240])      
        screen.blit(instructions2, [437,295])      
        screen.blit(instructions3, [472,325])      
        screen.blit(instructions4, [472,355])      
        screen.blit(instructions5, [452,385])      
        screen.blit(instructions6, [505,415])
        screen.blit(instructions7, [440,445])
        
        if "threedone" in keyinv:
            screen.blit(tick,(330,555))
            screen.blit(tick,(565,555))
            screen.blit(tick,(810,555))
        elif "twodone" in keyinv:
            screen.blit(tick,(330,555))
            screen.blit(tick,(565,555))
        elif "onedone" in keyinv:
            screen.blit(tick,(330,555))
            screen.blit(lock,(810,555))            
        else:
            screen.blit(lock,(565,555))
            screen.blit(lock,(810,555))
            
        lvl_one_rect = pg.draw.rect(screen, WHITE, [280,525,225,225],(5))
        lvl_two_rect = pg.draw.rect(screen, WHITE, [530,525,225,225],(5))
        lvl_three_rect = pg.draw.rect(screen, WHITE, [780,525,225,225],(5))

        if u_need_key == 1:
            screen.blit(need_key,(370,220))
            need_key_close = pg.Rect(850,220,70,70)
            if need_key_close.collidepoint(pos):
                u_need_key = 2
        elif u_need_key == 2:
            del need_key_close
            u_need_key = 0
        else:
            pass

        if transition == True:
            #wave_sfx.play()
            ycoord =-1000 
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    #pg.mixer.stop()
                    timergoing = False
                    selectmenu = False
                screen.blit(wave,(0,ycoord))
                pg.display.flip()

        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)

def information():

    global menuSelect

    info = True
    transition = False

    while info:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if back_rect.collidepoint(pos):
                        transition = True
                        menuSelect = 0

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_BACKSPACE:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()

        screen.blit(menu_ocean, (0,0))
        title_text = title_font.render("Information", True, BLACK)
        screen.blit(title_text, [400,52])
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        text3 = narrate_font.render("BACK", True, WHITE)
        screen.blit(text3, [34,42])
        screen.blit(informationimg,(50,200))

        if transition == True:
            ycoord =-1000 
            #wave_sfx.play()
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    info = False
                screen.blit(wave,(0,ycoord))
                pg.display.flip()

        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def log_in_or_sign_up():

    global menuSelect

    creditmenu = True
    transition = False

    while creditmenu:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if back_rect.collidepoint(pos):
                        transition = True
                        menuSelect = 0

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()

        screen.blit(menu_ocean, (0,0))
        title_text = title_font.render("Sign up/Log in", True, BLACK)
        screen.blit(title_text, [370,52])
        pg.draw.rect(screen, BLACK, [100,180,500,600])
        pg.draw.rect(screen, WHITE, [100,180,500,600],(4))
        pg.draw.rect(screen, BLACK, [700,180,500,600])
        pg.draw.rect(screen, WHITE, [700,180,500,600],(4))
        pg.draw.rect(screen, BLACK, [240,600,250,100])
        pg.draw.rect(screen, WHITE, [240,600,250,100],(4))
        pg.draw.rect(screen, BLACK, [840,600,250,100])
        pg.draw.rect(screen, WHITE, [840,600,250,100],(4))
        enter = title_font.render("Enter", True, WHITE)
        signup = title_font.render("Sign up", True, WHITE)
        login = title_font.render("Log in", True, WHITE)
        screen.blit(signup, (210,190))
        screen.blit(login, (830,190))
        username = info_font.render("Username:", True, WHITE)
        password = info_font.render("Password:", True, WHITE)
        verify_password = info_font.render("Verify Password:", True, WHITE)
        screen.blit(username, (110,300))
        screen.blit(password, (110,400))
        screen.blit(verify_password, (110,500))
        screen.blit(username, (710,300))
        screen.blit(password, (710,400))
        screen.blit(verify_password, (710,500))
        screen.blit(enter, (270,610))
        screen.blit(enter, (870,610))

        pg.draw.rect(screen, BLACK, [100,720,1100,80])
        pg.draw.rect(screen, WHITE, [100,720,1100,80], (5))
        screen.blit(mid_font.render("   THIS SECTION IS YET TO BE CODED", True, WHITE), (100,720))
        if transition == True:
            ycoord =-1000 
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    creditmenu = False
                screen.blit(wave,(0,ycoord))
                pg.display.flip()
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        text3 = narrate_font.render("BACK", True, WHITE)
        screen.blit(text3, [34,42])
        
        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def donation():

    global menuSelect

    donate_value = 0

    donation = True
    thanks = 0
    timer = 0
    transition = False

    while donation:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if back_rect.collidepoint(pos):
                        transition = True
                        menuSelect = 0
                    #takes back to main menu screen
                    if add_1.collidepoint(pos):
                        donate_value += 1
                    if add_5.collidepoint(pos):
                        donate_value += 5
                    if add_20.collidepoint(pos):
                        donate_value += 20
                    if add_100.collidepoint(pos):
                        donate_value += 100
                    if add_1000.collidepoint(pos):
                        donate_value += 1000
                    #add $x amount of money by clicking "Add $x to your donation" button
                    if reset_value.collidepoint(pos):
                        donate_value = 0
                        #reset the donation value
                    if enter_value.collidepoint(pos)and donate_value >= 1:
                        thanks = 1
                        #require minimum 1 dollar to donate

        screen.blit(menu_ocean, (0,0))
        screen.blit(canIMG, (715,185))
        title_text = title_font.render("Donation Screen", True, BLACK)
        screen.blit(title_text, [360,52])
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        text3 = narrate_font.render("BACK", True, WHITE)
        screen.blit(text3, [34,42])
        pg.draw.rect(screen, BLACK, [715,600,426,240])
        pg.draw.rect(screen, WHITE, [715,600,426,240],(4))
        pg.draw.rect(screen, BLACK, [40,180,500,600])
        pg.draw.rect(screen, WHITE, [40,180,500,600],(4))
        pg.draw.rect(screen, WHITE, [40,180,500,72],(4))
        add_1 = pg.draw.rect(screen, WHITE, [70,300,440,50],(4))
        add_5 = pg.draw.rect(screen, WHITE, [70,370,440,50],(4))
        add_20 = pg.draw.rect(screen, WHITE, [70,440,440,50],(4))
        add_100 = pg.draw.rect(screen, WHITE, [70,510,440,50],(4))
        add_1000 = pg.draw.rect(screen, WHITE, [70,580,440,50],(4))
        reset_value = pg.draw.rect(screen, WHITE, [70,660,200,70],(4))
        enter_value = pg.draw.rect(screen, WHITE, [310,660,200,70],(4))
        donate1 = info_font.render("      Add $1 to your donation", True, WHITE)
        donate5 = info_font.render("      Add $5 to your donation", True, WHITE)
        donate20 = info_font.render("     Add $20 to your donation", True, WHITE)
        donate100 = info_font.render("     Add $100 to your donation", True, WHITE)
        donate1000 = info_font.render("    Add $1000 to your donation", True, WHITE)
        donatelimit = info_font.render("    (Limit of $9999)", True, WHITE)
        infocompany = info_font.render("This reputable organisation", True, WHITE)
        infocompany2 = info_font.render("works tirelessly to ensure", True, WHITE)
        infocompany3 = info_font.render("a cleaner environment that", True, WHITE)
        infocompany4 = info_font.render("we can all be proud of!", True, WHITE)
        note1 = info_font.render("Note: log in for valid donations", True, WHITE)
        screen.blit(donate1,(88,310))
        screen.blit(donate5,(88,380))
        screen.blit(donate20,(85,450))
        screen.blit(donate100,(82,520))
        screen.blit(donate1000,(80,590))
        screen.blit(donatelimit,(155,260))
        screen.blit(infocompany,(742,620))
        screen.blit(infocompany2,(752,650))
        screen.blit(infocompany3,(747,680))
        screen.blit(infocompany4,(777,710))
        screen.blit(note1,(722,770))


        if donate_value > 9999: 
            thanks = 2
        if thanks == 0:
            donate = mid_font.render(f" Donate: ${donate_value}", True, WHITE)
        elif thanks == 1:
            if timer == 0:
                timer = 91
            elif timer > 1:
                donate = mid_font.render("   Thank You!", True, WHITE)
                timer -= 1
            elif timer == 1:
                thanks = 0
                timer = 0
            donate_value = 0
        elif thanks == 2:
            if timer == 0:
                timer = 91
            elif timer > 1:
                donate = mid_font.render("        Error", True, WHITE)
                timer -= 1
            elif timer == 1:
                thanks = 0
                timer = 0
            donate_value = 0
        screen.blit(donate,(100, 190))
        #thanks variable to change the message
        #timer based on 60 fps to display changed message temporarily

        enter = narrate_font.render(" ENTER", True, WHITE)
        reset = narrate_font.render(" DELETE", True, WHITE)
        screen.blit(enter,(340, 670))
        screen.blit(reset,(90, 670))


        if transition == True:
            ycoord =-1000 
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    donation = False
                screen.blit(wave,(0,ycoord))
                pg.display.flip()
        
        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)

def narrate1():

    global menuSelect
    transition=False
    pg.time.set_timer(pg.USEREVENT, 1000)
    counter = 6

    narration = True
    while narration:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()

            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.USEREVENT: 
                counter -= 1.5
                if counter > 0:
                    counter -=1
                else:
                    transition = True
                    menuSelect = 11

        screen.blit(underwaternarrate, (0,0))
        title_text = title_font.render("Underwater Research Lab", True, WHITE)
        screen.blit(title_text, (100,50))
        if transition == True:
            ycoord =-1000 
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    narration = False
                screen.blit(wave,(0,ycoord))
                pg.display.flip()

        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)
        
def narrate2():
    global menuSelect
    pg.time.set_timer(pg.USEREVENT, 1000) #timer every 1000 milliseconds (aka 1 second)
    counter = 20
    sentence1 = False
    sentence2 = False
    sentence3 = False
    breaking = False
    #establish this to prevent "error object blitting doesn't exist"
    transition=False
    narration = True
    while narration:
        for event in pg.event.get():
            if event.type == pg.USEREVENT: 
                if counter > 0:
                    counter -=1.5 #every second 1.5 is taken away from the counter variable
                    if counter <=17: #occurs after 2 seconds 
                        sentence1 = True
                    if counter <=14: #occurs after 4 seconds
                        sentence2 = True
                    if counter <=8: #occurs after 8 seconds
                        sentence3 = True
                    if counter <=2: # occurs after 12 seonds
                        breaking = True
                else:
                    transition = True
                    menuSelect = 5 #takes to next part of cutscene
        screen.blit(lab1, (-102,0))
        screen.blit(playersit, (630,240))
        pg.draw.rect(screen, BLACK, [0,0,1300,100])
        pg.draw.rect(screen, WHITE, [0,0,1300,100], (2))
        text1 = narrate_font.render("This is insane!", True, WHITE)
        text2 = narrate_font.render("Sea levels are rising super fast 'cause of climate change!", True, WHITE)
        text3 = narrate_font.render("But hey! This shouldn't have much of an effect on me… right?", True, WHITE)
        breaktext = narrate_font.render("*CRUNCH*", True, WHITE)
        if sentence1 == True:
            screen.blit(text1,(25,5))
        if sentence2 == True:
            screen.blit(text2,(300,5))
        if sentence3 == True:
            screen.blit(text3,(25,50))
        if breaking == True:
            screen.blit(breaktext,(1100,50))
            screen.blit(brken_glass, (100,150))
            screen.blit(brken_glass, (950,150))
        #after each time threshold passes, a new text is displayed until the breakage.
        
        text4 = narrate_font.render("Personal Protective", True, BLUE)
        text5 = narrate_font.render("Equipment Room", True, BLUE)
        screen.blit(text4,(500,600))
        screen.blit(text5,(515,640))

        pg.draw.rect(screen, BLACK, [580,740,175,90])
        pg.draw.rect(screen, WHITE, [580,740,175,90], (2))


        if transition == True:
            ycoord =-100
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    if "narrate" in keyinv:
                        keyinv.remove("narrate")
                    else:
                        pass
                    timergoing = False
                    narration = False

        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)

def level_1_1():

    global menuSelect
    transition = False

    narration = True
    while narration:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if ppe_room.collidepoint(pos):
                        transition = True
                        menuSelect = 12
                        

            if event.type == pg.KEYDOWN:
                check_input(event.key, True)
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()

            if event.type == pg.KEYUP:
                check_input(event.key, False)

        screen.blit(lab1, (-102,0))
        pg.draw.rect(screen, BLACK, [0,0,1300,100])
        pg.draw.rect(screen, WHITE, [0,0,1300,100], (2))

        ppe_room = pg.draw.rect(screen, BLACK, [580,740,175,90])
        pg.draw.rect(screen, WHITE, [580,740,175,90], (2))

        screen.blit(playersit, (630,240))

        text1 = narrate_font.render("Personal Protective", True, BLUE)
        text2 = narrate_font.render("Equipment Room", True, BLUE)
        text3 = narrate_font.render("ENTER", True, WHITE)
        screen.blit(text1,(500,600))
        screen.blit(text2,(515,640))
        screen.blit(text3,(610,760))
        text4 = menu_options_font.render("Water will soon flood the room...escape!!!", True, WHITE)
        screen.blit(text4,(25,10))
        screen.blit(brken_glass, (100,150))
        screen.blit(brken_glass, (950,150))


        if transition == True:
            ycoord = 2
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    narration = False
                screen.blit(wave,(0,-1200))
                pg.display.flip()

        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)
        
def level1_2():

    global menuSelect, total_time
    transition = False
    counter, timetext = 10, "10"
    clear_list()
    n_rubbish = 0
    max_rubbish = 5
    player_input["left"] = False
    player_input["right"] = False
    player_input["up"] = False
    #player_input is a list with true/false attributed to each item (movement toggle)

    Platform(200, 620, 230, 38, conv_belt)
    Platform(200, 270, 230, 38, conv_belt)
    Platform(450, 450, 230, 38, conv_belt)
    Platform(700, 350, 230, 38, conv_belt)
    Platform(950, 300, 230, 38, conv_belt)
    rubbishobj(1030, 270, 70, 44)
    rubbishobj(1190, 750, 70, 44)
    rubbishobj(250, 235, 70, 44)
    rubbishobj(200, 750, 70, 44)
    rubbishobj(1210, 350, 70, 44)
    hole = holeobj(750, 75, 200, 30)
    player = Player(10, 620, 45, 210, 4)
    #imported class objects

    waveOBJ = None #avoids error "waveOBJ isnt defined" by defining
    waterrise = False #toggle for water rising
    pg.time.set_timer(pg.USEREVENT, 1000)

    lvl1 = True
    while lvl1:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()                    
            if event.type == pg.KEYDOWN:
                check_input(event.key, True) #a function that takes the key, and sets it to the second input (True)
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.KEYUP:
                check_input(event.key, False) #makes the key false

            if event.type == pg.USEREVENT: 
                counter -= 1
                total_time += 1 #used to calculate overall high-score based on time taken throughout game
                if counter > 0:
                    timetext = str(counter).rjust(3)
                else:
                    timetext = "0"
                    waterrise = True
                    pg.time.set_timer(pg.USEREVENT, 0) #stop tick as redundant

        screen.blit(w_room, (0,100))
        pg.draw.rect(screen, BLACK, [0,0,1300,100])
        pg.draw.rect(screen, WHITE, [0,0,1300,100], (2))
        headrect = pg.Rect(player.x+40, player.y,20,20)
        #a head object for contact with water.

        text4 = narrate_font.render(f"Time until water enters:{timetext} Collect all the rubbish ({n_rubbish}/6) and go upstairs!", True, WHITE)
        screen.blit(text4,(15,10)) #f-string used to easily write variables in

        for r in rubbishlist:
            if check_collisions(r, player) and r in objects:
                n_rubbish += 1
                objects.remove(r)
                rubbishlist.remove(r)
            #collision ensures removal of object from all associated lists, while adding up the pieces of rubbish collected too

        if waterrise:
            if waveOBJ == None:
                waveOBJ = waveup(-100,850,1500,800)
            else:
                waverect = pg.Rect(waveOBJ.x, waveOBJ.y, 1500, 800)
                if headrect.colliderect(waverect):
                    player.currento -= 3
                    if player.currento<= 0:
                        player.currenth -=13
                        if player.currenth <=0:
                            transition = True
                            menuSelect = 3
                else:
                    if player.currento < 400:
                        player.currento +=1
                    else:
                        player.currento = 400
            #section explained in pseudocode annotations
                    
                
        if n_rubbish == max_rubbish and check_collisions(hole, player):
            keyinv.append("onedone")
            lvl1 = False
            menuSelect = 3
            objects.clear()
            #changes level screen and unlocks next level if all rubbish is collected,
            #and the player is making contact with the hole to next floor

        for obj in objects:
            obj.update()
            #updates the screen with all the objects listed at start of subroutine

        if transition == True:
            ycoord = 2
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    lvl1 = False
                screen.blit(wave,(0,-1200))
                pg.display.flip()

        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)
        
def level_2():

    global menuSelect, total_time
    transition = False
    counter, timetext = 15, "15".rjust(3)

    clear_list()
    player_input["left"] = False
    player_input["right"] = False
    player_input["up"] = False

    hole = holeobj(750, 75, 200, 30)
    Platform(200, 620, 230, 38, conv_belt)
    Platform(450, 450, 230, 38, conv_belt)
    Platform(700, 300, 230, 38, conv_belt)
    Platform(1000, 300, 230, 38, conv_belt)
    keyobj(1100, 250, 40, 40)
    gearobj(490, 670, 197, 122)
    cageobj(450, 650, 200, 200)
    player = Player(10, 620, 45, 210, 4)

    geartoggle = False
    exit_toggle = False
    pg.time.set_timer(pg.USEREVENT, 1000)
    waterrise = False
    waveOBJ = None
    narration = True
    while narration:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()

            if event.type == pg.KEYDOWN:
                check_input(event.key, True)
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()

            if event.type == pg.KEYUP:
                check_input(event.key, False)

            if event.type == pg.USEREVENT: 
                counter -= 1
                total_time += 1
                if counter > 0:
                    timetext = str(counter).rjust(3)
                else:
                    timetext = "0"
                    waterrise = True

        screen.blit(w_room, (0,100))
        pg.draw.rect(screen, BLACK, [0,0,1300,100])
        pg.draw.rect(screen, WHITE, [0,0,1300,100], (2))
        headrect = pg.Rect(player.x+40, player.y,20,20)

        text4 = narrate_font.render(f"Time until water enters:{timetext} Get your water suit then go through the hatch!", True, WHITE)
        screen.blit(text4,(15,10))

        for k in gamekey:
            if check_collisions(k, player) and k in objects:
                objects.remove(k)
                gamekey.remove(k)
                for c in cages:
                    if c in objects:
                        objects.remove(c)
                        cages.remove(c)
                geartoggle = True

        for g in gear:
            if check_collisions(g, player) and g in objects and geartoggle == True:
                objects.remove(g)
                gear.remove(g)
                exit_toggle = True

        if waterrise:
            if waveOBJ == None:
                waveOBJ = waveup(-100,850,1500,800)
            else:
                waverect = pg.Rect(waveOBJ.x, waveOBJ.y, 1500, 800)
                if headrect.colliderect(waverect):
                    player.currento -= 3
                    if player.currento<= 0:
                        player.currenth -=13
                        if player.currenth <=0:
                            transition = True
                            menuSelect = 3
                else:
                    if player.currento < 400:
                        player.currento +=2
                    else:
                        player.currento = 400
                    
                
        if exit_toggle and check_collisions(hole, player):
            keyinv.append("twodone")
            narration = False
            menuSelect = 3
            objects.clear()
        
        for obj in objects:
            obj.update()

        if transition == True:
            ycoord = 2
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    narration = False
                screen.blit(wave,(0,-1200))
                pg.display.flip()

        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)

def level_3():

    global menuSelect, total_time
    transition = False
    counter, timetext = 30, "30".rjust(3)

    clear_list()
    player_input["left"] = False
    player_input["right"] = False
    player_input["up"] = False
    player_input["down"] = False
    oil(900,450,143,94)
    oil(500,450,143,94)
    oil(100,500,143,94)
    oil(100,350,143,94)
    oil(300,150,143,94)
    oil(700,250,143,94)
    oil(300,650,143,94)
    oil(700,650,143,94)
    oil(1100,650,143,94)
    oil(900,750,143,94)
    oil(500,750,143,94)
    buttonobj(10,130,50,50)
    buttonobj(1200,130,50,50)
    buttonobj(1200,800,50,50)

    player = Player_underwater(10, 620, 126, 40, 4)

    button_count = 0

    pg.time.set_timer(pg.USEREVENT, 1000)
    narration = True
    while narration:

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()

            if event.type == pg.KEYDOWN:
                check_input(event.key, True)
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 0
                if event.key == pg.K_q:
                    pg.quit()
                    quit()

            if event.type == pg.KEYUP:
                check_input(event.key, False)

            if event.type == pg.USEREVENT: 
                counter -= 1
                total_time += 1
                if counter > 0:
                    timetext = str(counter).rjust(3)
                else:
                    transition = True
                    menuSelect = 9

        screen.blit(bglast, (0,90))
        screen.blit(reactor,(450,390))
        pg.draw.rect(screen, BLACK, [0,0,1300,100])
        pg.draw.rect(screen, WHITE, [0,0,1300,100], (2))

        text4 = narrate_font.render(f"Time until water enters:{timetext} Avoid oil and stabilise the reactor! {button_count}/3 buttons", True, WHITE)
        screen.blit(text4,(15,10))
                
        for o in oils:
            if check_collisions(o, player) and o in objects:
                player.currenth -=5
                if player.currenth <=0:
                        transition = True
                        menuSelect = 9
        
        for b in buttons:
            if check_collisions(b, player) and b in objects:
                objects.remove(b)
                buttons.remove(b)
                button_count+=1

        if button_count == 3:
            keyinv.append("threedone")
            transition = True
            menuSelect = 8

        for obj in objects:
            obj.update()

        if transition == True:
            ycoord = -1000
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    narration = False
                    transition = False
                screen.blit(wave,(0,ycoord))
                pg.display.flip()

        pg.display.update()

        # --- Limit to 60 frames per second
        clock.tick(60)

def lose_screen():
    global menuSelect
    clear_list()
    pg.time.set_timer(pg.USEREVENT, 1000)
    counter = 10
    deathmsg2 = False
    dead = True

    transition = False

    while dead:
        screen.fill(BLACK)
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 3
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if event.button == 1:
                        pos = pg.mouse.get_pos()
                        if back_rect.collidepoint(pos):
                            transition = True
                            menuSelect = 3
            if event.type == pg.USEREVENT: 
                counter -= 0.5
                if counter > 0:
                    counter -=1
                    if counter <=5:
                        deathmsg2 = True


        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        text3 = narrate_font.render("BACK", True, WHITE)
        screen.blit(text3, [34,42])
        death = menu_options_font.render("You couldn't fix the lava reactor in time...", True, WHITE)
        screen.blit(death, [10,100])
        if deathmsg2 == True:
            death2 = menu_options_font.render("The oceans are boiling, try again!", True, WHITE)
            screen.blit(death2, [100, 180])
            screen.blit(ocean_boil, (180,300))
        if transition == True:
            ycoord =-1000 
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    dead = False
                screen.blit(wave,(0,ycoord))
                pg.display.flip()

        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

def win_screen():
    global menuSelect,total_time
    clear_list()
    pg.time.set_timer(pg.USEREVENT, 1000)
    counter = 10
    score = False
    win = True
    transition = False
    actualscore = (100-total_time)

    while win:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                quit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_b:
                    transition = True
                    menuSelect = 3
                if event.key == pg.K_q:
                    pg.quit()
                    quit()
            if event.type == pg.MOUSEBUTTONDOWN:
                if event.button == 1:
                    pos = pg.mouse.get_pos()
                    if event.button == 1:
                        pos = pg.mouse.get_pos()
                        if back_rect.collidepoint(pos):
                            transition = True
                            menuSelect = 3
                        if donaterect.collidepoint(pos):
                            transition = True
                            menuSelect = 2

            if event.type == pg.USEREVENT: 
                counter -= 0.5
                if counter > 0:
                    counter -=1
                    if counter <=5:
                        score = True
        screen.blit(menu_ocean, (0,0))
        pg.draw.rect(screen, BLACK, [225,75,850,200])
        pg.draw.rect(screen, WHITE, [225,75,850,200],(5))
        pg.draw.rect(screen, BLACK, [85,385,440,300])
        pg.draw.rect(screen, WHITE, [85,385,440,300],(5))
        pg.draw.rect(screen, BLACK, [685,385,440,300])
        pg.draw.rect(screen, WHITE, [685,385,440,300],(5))
        donaterect = pg.draw.rect(screen, BLACK, [1165,728,120,60])
        pg.draw.rect(screen, BLACK, [40,728,1245,60])
        pg.draw.rect(screen, WHITE, [40,728,1245,60], (5))
        pg.draw.rect(screen, WHITE, [1165,728,120,60], (5))
        back_rect = pg.draw.rect(screen, BLACK, [25,25,125,65])
        pg.draw.rect(screen, WHITE, [25,25,125,65],(5))
        text3 = narrate_font.render("BACK", True, WHITE)
        screen.blit(text3, [34,42])
        win1 = level_font.render("Well Done!!", True, WHITE)
        screen.blit(win1, [250,100])
        final_score1 = narrate_font.render("Your final score was...", True, WHITE)
        screen.blit(final_score1, [110,425])
        conclusion = info_font.render("The oceans are safe! for now...", True, WHITE)
        screen.blit (conclusion, (700, 410))
        loginpls = narrate_font.render("If you haven't logged in already, save your score with an account  here", True, WHITE)
        screen.blit (loginpls, (50, 735))
        screen.blit (safe_ocean, (725,455))

        if score == True:
            scoretext = score_font.render(f"{actualscore},000", True, WHITE)
            screen.blit(scoretext, [100, 500])

        if transition == True:
            ycoord =-1000 
            timergoing= True
            while timergoing:
                ycoord +=6
                if ycoord >=50:
                    timergoing = False
                    win = False
                screen.blit(wave,(0,ycoord))
                pg.display.flip()

        pg.display.update()
     
        # --- Limit to 60 frames per second
        clock.tick(60)

mainMenu()

while True:
    if menuSelect == 0:
        mainMenu()
    elif menuSelect == 1:
        information()
    elif menuSelect == 2:
        log_in_or_sign_up()
    elif menuSelect == 3:
        level_select()
    elif menuSelect == 4:
        donation()
    elif menuSelect == 5:
        level_1_1()
    elif menuSelect == 6:
        level_2()
    elif menuSelect == 7:
        level_3()
    elif menuSelect == 8:
        win_screen()
    elif menuSelect == 9:
        lose_screen()
    elif menuSelect == 10:
        narrate1()
    elif menuSelect == 11:
        narrate2()
    elif menuSelect == 12:
        level1_2()