import tkinter as tk
from PIL import Image,ImageTk
#PIL is pillow library


#black wwindow bnana joh humare code /saari chize hold krgi
root=tk.Tk() #blank wwindow ban gyi and iss root ke andr saari chize store hongi
cart={}#saara add to cart isme aayega
root.title("first project")#yeh screen pr nhi pr title bar pr dikha jaha maximize,minimize ke option hote hai
root.geometry("500x400")


#first image loading
image_1=Image.open("girl_left.png")
image_1_resized=image_1.resize((150,150))
image_left=ImageTk.PhotoImage(image_1_resized)

#second image loading
image_2=Image.open("girl_right.png")#isse image khulgi aur
image_2_resized=image_2.resize((150,150))#isse photos ka size adjust kr rhe hai
image_right=ImageTk.PhotoImage(image_2_resized)#iss line se python image ko aise format mein convert krta hai jisko Tkinter smjh ske aur screen pr dikha ske


#horizontal frame bnana
frame=tk.Frame(root)
frame.pack(pady=30)#isse thoda upr and necche space reh jayega

#left image ko frame mein dala
left_image=tk.Label(frame,image=image_left)
left_image.pack(side=tk.LEFT,padx=10)#geometry manager iski help se labels,buttons,figures windoww pr set hongi


#resturnat ka name dikhana uske liye use krnge tk.label
new_label=tk.Label(frame,text="Hello Foodies",font=("Calligraphy",25,"bold"),fg="blue",bd=3,relief="solid",bg="#FFF176")
new_label.pack(side=tk.LEFT,padx=10)#yeh screen pr dikhayega yeh funcation upr se start krta hai and top pr centre mein text likta hai


#right image ko frame mein daalna
right_image=tk.Label(frame,image=image_right)
right_image.pack(side=tk.LEFT,padx=10)


#navigation bar code
#ne frame for buttons
new_frame=tk.Frame(root)
new_frame.pack(pady=20)

star="="*310
star_l=tk.Label(new_frame,text=star,fg="black")
star_l.pack(pady=5)


#buttons bnana
pizza_button=tk.Button(new_frame,text="Pizzas",font=("arial",12,"bold"),fg="white",bg="#E53935",bd=2,relief="raised",cursor="hand2")
pizza_button.pack(side=tk.LEFT,padx=30)

beverages_button=tk.Button(new_frame,text="Beverages",font=("arial",12,"bold"),fg="white",bg="#AB1233",bd=2,relief="raised",cursor="hand2")
beverages_button.pack(side=tk.LEFT,padx=30)


sandwiches_button=tk.Button(new_frame,text="Sandwiches",font=("arial",12,"bold"),fg="white",bg="#7BAB12",bd=2,relief="raised",cursor="hand2")
sandwiches_button.pack(side=tk.LEFT,padx=30)


breads_button=tk.Button(new_frame,text="Breads",font=("arial",12,"bold"),fg="white",bg="#3612AB",bd=2,relief="raised",cursor="hand2")
breads_button.pack(side=tk.LEFT,padx=30)


pasta_button=tk.Button(new_frame,text="Pasta",font=("arial",12,"bold"),fg="white",bg="#AB12AB",bd=2,relief="raised",cursor="hand2")
pasta_button.pack(side=tk.LEFT,padx=30)


noodles_button=tk.Button(new_frame,text="Noodles",font=("arial",12,"bold"),fg="white",bg="#AB5C12",bd=2,relief="raised",cursor="hand2")
noodles_button.pack(side=tk.LEFT,padx=30)


ice_button=tk.Button(new_frame,text="Icecreams",font=("arial",12,"bold"),fg="white",bg="#12AB1C",bd=2,relief="raised",cursor="hand2")
ice_button.pack(side=tk.LEFT,padx=30)


sweets_button=tk.Button(new_frame,text="sweets",font=("arial",12,"bold"),fg="white",bg="#12AB97",bd=2,relief="raised",cursor="hand2")
sweets_button.pack(side=tk.LEFT,padx=30)


paneer_button=tk.Button(new_frame,text="Paneer dishes",font=("arial",12,"bold"),fg="white",bg="#AB1294",bd=2,relief="raised",cursor="hand2")
paneer_button.pack(side=tk.LEFT,padx=30)


soups_button=tk.Button(new_frame,text="Soups",font=("arial",12,"bold"),fg="white",bg="#127DAB",bd=2,relief="raised",cursor="hand2")
soups_button.pack(side=tk.LEFT,padx=10)


#new frame for menu items
new2_frame=tk.Frame(root)
new2_frame.pack(pady=20,fill="both",expand=True)
# --- Quantity Badhane Ke Liye ---
def add_to_cart(item_name, category_func):
    if item_name in cart:
        cart[item_name] += 1
    else:
        cart[item_name] = 1
    category_func()   # Yeh screen ke plus/minus ko update karega
    update_cart_bar() # Yeh neeche ki green bar ko live update karega

# --- Quantity Ghatane Ke Liye ---
def remove_from_cart(item_name, category_func):
    if item_name in cart:
        cart[item_name] -= 1
        if cart[item_name] == 0:
            del cart[item_name]
    category_func()   # Screen refresh
    update_cart_bar() # Green bar refresh
#function
def pizza():
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    pizza_title = tk.Label(new2_frame, text="Hot and Yummy Pizzas", font=("Arial", 16, "bold"), fg="red")
    pizza_title.pack(pady=10)
    
    # Pizza data
    pizza_items = [
        {"name": "Cheese burst pizza", "price": "Rs.199"},
        {"name": "Veg pizza", "price": "Rs.89"},
        {"name": "Volcano cheese burst pizza", "price": "Rs.245"}
    ]
    
    for item in pizza_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, pizza)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, pizza)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, pizza)).pack(side=tk.LEFT)

pizza_button.config(command=pizza)
def sand():
    # Pehle screen saaf karo
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    sand_title = tk.Label(new2_frame, text="Hot and Fresh Sandwiches", font=("Arial", 16, "bold"), fg="darkgreen")
    sand_title.pack(pady=10)
    
    # Sandwiches ka data jo aapne likha tha
    sand_items = [
        {"name": "cheese samdich", "price": "Rs.159"},
        {"name": "veg sandwich", "price": "Rs.199"}
    ]
    
    # Loop chalakar items aur buttons banana
    for item in sand_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, sand)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, sand)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, sand)).pack(side=tk.LEFT)

# Button connection
sandwiches_button.config(command=sand)
def bev():
    # Pehle screen saaf karo
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    bev_title = tk.Label(new2_frame, text="Chilled Beverages", font=("Arial", 16, "bold"), fg="blue")
    bev_title.pack(pady=10)
    
    # Beverages ka data jo aapne likha tha
    bev_items = [
        {"name": "Thumbs up", "price": "Rs.99/vessel"},
        {"name": "mountain dew", "price": "Rs.120/vessel"}
    ]
    
    # Loop chalakar items aur buttons banana
    for item in bev_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, bev)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, bev)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, bev)).pack(side=tk.LEFT)

# Button connection
beverages_button.config(command=bev)   



def paneer():
    # Pehle screen saaf karo
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    paneer_title = tk.Label(new2_frame, text="Delicious Paneer Dishes", font=("Arial", 16, "bold"), fg="darkorange")
    paneer_title.pack(pady=10)
    
    # Paneer ka data jo aapne likha tha
    paneer_items = [
        {"name": "Paneer Butter Masala", "price": "Rs.230/plate"},
        {"name": "Kadhai Paneer", "price": "Rs.240/plate"},
        {"name": "Shahi Paneer", "price": "Rs.220/plate"}
    ]
    
    # Loop chalakar items aur buttons banana
    for item in paneer_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, paneer)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, paneer)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, paneer)).pack(side=tk.LEFT)

# Button connection
paneer_button.config(command=paneer)

def sweet():
    # Pehle screen saaf karo
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    p_titlentk = tk.Label(new2_frame, text="Fresh and Tempting Sweets", font=("Arial", 16, "bold"), fg="magenta")
    p_titlentk.pack(pady=10)
    
    # Sweets ka data jo aapne likha tha
    sweet_items = [
        {"name": "Gulab Jamun", "price": "Rs.200/kg"},
        {"name": "Kaju Katli", "price": "Rs.800/kg"},
        {"name": "Rasgulla", "price": "Rs.180/kg"}
    ]
    
    # Loop chalakar items aur buttons banana
    for item in sweet_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, sweet)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, sweet)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, sweet)).pack(side=tk.LEFT)

# Button connection
sweets_button.config(command=sweet)


def bread():
    # Pehle screen saaf karo
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    b_titlent = tk.Label(new2_frame, text="Freshly baked and hot Indian Breads", font=("Arial", 16, "bold"), fg="brown")
    b_titlent.pack(pady=10)
    
    # Breads ka data jo aapne likha tha
    bread_items = [
        {"name": "Butter Naan", "price": "Rs.40/piece"},
        {"name": "Mixed Veg Stuff Naan", "price": "Rs.80/piece"},
        {"name": "Missi Roti", "price": "Rs.30/piece"}
    ]
    
    # Loop chalakar items aur buttons banana
    for item in bread_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, bread)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, bread)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, bread)).pack(side=tk.LEFT)

# Button connection check kar lena pehle se sahi hai
breads_button.config(command=bread) 

def nood():
    # Pehle screen saaf karo
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    n_titlent = tk.Label(new2_frame, text="Spicy and Delicious Noodles", font=("Arial", 16, "bold"), fg="purple")
    n_titlent.pack(pady=10)
    
    # Noodles ka data jo aapne likha tha
    noodle_items = [
        {"name": "Chilli Garlic Noodles", "price": "Rs.200/plate"},
        {"name": "Singapuri Noodles", "price": "Rs.220/plate"},
        {"name": "Hakha Noodles", "price": "Rs.180/plate"}
    ]
    
    # Loop chalakar items aur buttons banana
    for item in noodle_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, nood)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, nood)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, nood)).pack(side=tk.LEFT)

# Button connection check kar lena pehle se sahi hai
noodles_button.config(command=nood)

def soups():
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    ps_title = tk.Label(new2_frame, text="Fresh and Tangy Soups", font=("Arial", 16, "bold"), fg="darkgreen")
    ps_title.pack(pady=10)
    
    # Soups ka data
    soup_items = [
        {"name": "Tomato Soup", "price": "Rs.99/bowl"},
        {"name": "Hot and Sour soup", "price": "Rs.199/bowl"},
        {"name": "Corn soup", "price": "Rs.145/bowl"}
    ]
    
    # Loop chalakar har item ke aage dynamic button banana
    for item in soup_items:
        name = item["name"]
        price = item["price"]
        
        # Ek horizontal line har item ke liye
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        # Left Side: Name & Price
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        # Right Side: Controls Frame
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        # Agar item cart mein hai toh +/- buttons dikhao
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, soups)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, soups)).pack(side=tk.LEFT)
        else:
            # Agar cart mein nahi hai toh normal Add button
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, soups)).pack(side=tk.LEFT)

# Button connection check kar lena pehle se sahi hai
soups_button.config(command=soups)
def i():
    # Pehle screen saaf karo
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    pi_titlentk = tk.Label(new2_frame, text="Cold and sweet Icecreams", font=("Arial", 16, "bold"), fg="cyan")
    pi_titlentk.pack(pady=10)
    
    # Icecreams ka data jo aapne likha tha
    icecream_items = [
        {"name": "Chocolate Icecream", "price": "Rs.49/scoop"},
        {"name": "Mango Icecream", "price": "Rs.45/scoop"},
        {"name": "Vanilla Icecream", "price": "Rs.39/scoop"}
    ]
    
    # Loop chalakar items aur buttons banana
    for item in icecream_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, i)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, i)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, i)).pack(side=tk.LEFT)

# Button connection check kar lena pehle se sahi hai
ice_button.config(command=i)

def pas():
    # Pehle screen saaf karo
    for widget in new2_frame.winfo_children():
        widget.destroy()
        
    # Title
    pa_title = tk.Label(new2_frame, text="Cheesy and Desi Pasta", font=("Arial", 16, "bold"), fg="orange")
    pa_title.pack(pady=10)
    
    # Pasta ka data jo aapne likha tha
    pasta_items = [
        {"name": "Red sauce Pasta", "price": "Rs.200/vessel"},
        {"name": "White sauce Pasta", "price": "Rs.220/vessel"}
    ]
    
    # Loop chalakar items aur buttons banana
    for item in pasta_items:
        name = item["name"]
        price = item["price"]
        
        row_frame = tk.Frame(new2_frame)
        row_frame.pack(pady=5, fill="x", padx=150)
        
        lbl_text = tk.Label(row_frame, text=f"{name}  -  {price}", font=("Arial", 12))
        lbl_text.pack(side=tk.LEFT)
        
        btn_frame = tk.Frame(row_frame)
        btn_frame.pack(side=tk.RIGHT)
        
        if name in cart:
            qty = cart[name]
            tk.Button(btn_frame, text="-", bg="red", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: remove_from_cart(n, pas)).pack(side=tk.LEFT)
            
            tk.Label(btn_frame, text=f" {qty} ", font=("Arial", 10, "bold")).pack(side=tk.LEFT)
            
            tk.Button(btn_frame, text="+", bg="green", fg="white", font=("Arial", 9, "bold"), width=2,
                      command=lambda n=name: add_to_cart(n, pas)).pack(side=tk.LEFT)
        else:
            tk.Button(btn_frame, text="Add +", bg="green", fg="white", font=("Arial", 9, "bold"), padx=5,
                      command=lambda n=name: add_to_cart(n, pas)).pack(side=tk.LEFT)

# Button connection check kar lena pehle se sahi hai
pasta_button.config(command=pas)
# ==================== BOTTOM CART STATUS BAR ====================

# 1. Pehle humne bottom bar ke liye ek horizontal frame banaya
cart_bar_frame = tk.Frame(root, bg="#2E7D32", height=50)
cart_bar_frame.pack(side=tk.BOTTOM, fill="x")

# 2. Left side ka text label (Shuru mein khali dikhega)
cart_summary_label = tk.Label(cart_bar_frame, text="Cart is empty 🛒", font=("Arial", 12, "bold"), fg="white", bg="#2E7D32")
cart_summary_label.pack(side=tk.LEFT, padx=20, pady=10)

# 3. Final Checkout Button (Iska click bill window kholega)
checkout_btn = tk.Button(cart_bar_frame, text="Proceed to Pay ➡️", font=("Arial", 11, "bold"), 
                         fg="#2E7D32", bg="white", bd=0, padx=15, cursor="hand2", command=lambda: generate_bill())

# 4. Saare items ka exact price map karne ke liye dictionary
price_dict = {
    "Cheese burst pizza": 199, 
    "Veg pizza": 89, 
    "Volcano cheese burst pizza": 245,
    "Tomato Soup": 99, 
    "Hot and Sour soup": 199, 
    "Corn soup": 145,
    "Butter Naan": 40, 
    "Mixed Veg Stuff Naan": 80, 
    "Missi Roti": 30,
    "Chilli Garlic Noodles": 200, 
    "Singapuri Noodles": 220, 
    "Hakha Noodles": 180,
    "Chocolate Icecream": 49, 
    "Mango Icecream": 45, 
    "Vanilla Icecream": 39,
    "Paneer Butter Masala": 230, 
    "Kadhai Paneer": 240, 
    "Shahi Paneer": 220,
    "Gulab Jamun": 200, 
    "Kaju Katli": 800, 
    "Rasgulla": 180,
    "Thumbs up": 99, 
    "mountain dew": 120,
    "cheese samdich": 159, 
    "veg sandwich": 199,
    "Red sauce Pasta": 200, 
    "White sauce Pasta": 220
}

# 5. Cart Bar ko items ke hisab se refresh karne ka logic
def update_cart_bar():
    total_items = 0
    total_bill = 0
    
    for item_name, qty in cart.items():
        total_items += qty
        if item_name in price_dict:
            total_bill += price_dict[item_name] * qty
            
    if total_items > 0:
        # Ekdam dhyan se check karna quotes sahi hain ya nahi
        cart_summary_label.config(text=f"🛒 {total_items} Items Added | Total: Rs. {total_bill}")
        checkout_btn.pack(side=tk.RIGHT, padx=20, pady=5)
    else:
        cart_summary_label.config(text="Cart is empty 🛒")
        checkout_btn.pack_forget()

# ==================== BILL GENERATION POPUP ====================

def generate_bill():
    # Ek nayi sunder popup raseed window khulegi
    bill_window = tk.Toplevel(root)
    bill_window.title("Tax Invoice / Receipt")
    bill_window.geometry("450x550")
    bill_window.config(bg="#F5F5F5")
    
    # Invoice Header
    tk.Label(bill_window, text="🧾 DIGITAL RESTAURANT", font=("Courier", 16, "bold"), bg="#F5F5F5").pack(pady=10)
    tk.Label(bill_window, text="------------------------------------------", font=("Courier", 12), bg="#F5F5F5").pack()
    
    # Table Headings
    table_header = tk.Frame(bill_window, bg="#F5F5F5")
    table_header.pack(fill="x", padx=20)
    tk.Label(table_header, text="Item Name", font=("Courier", 11, "bold"), bg="#F5F5F5").pack(side=tk.LEFT)
    tk.Label(table_header, text="Total", font=("Courier", 11, "bold"), bg="#F5F5F5").pack(side=tk.RIGHT)
    tk.Label(table_header, text="Qty", font=("Courier", 11, "bold"), bg="#F5F5F5").pack(side=tk.RIGHT, padx=40)
    
    tk.Label(bill_window, text="------------------------------------------", font=("Courier", 12), bg="#F5F5F5").pack()
    
    grand_total = 0
    
    # Selected items ki list print karna
    for item_name, qty in cart.items():
        item_cost = price_dict.get(item_name, 0) * qty
        grand_total += item_cost
        
        row = tk.Frame(bill_window, bg="#F5F5F5")
        row.pack(fill="x", padx=20, pady=3)
        
        tk.Label(row, text=item_name[:18], font=("Courier", 10), bg="#F5F5F5", anchor="w").pack(side=tk.LEFT)
        tk.Label(row, text=f"Rs.{item_cost}", font=("Courier", 10), bg="#F5F5F5").pack(side=tk.RIGHT)
        tk.Label(row, text=f"x{qty}", font=("Courier", 10), bg="#F5F5F5").pack(side=tk.RIGHT, padx=50)

    tk.Label(bill_window, text="------------------------------------------", font=("Courier", 12), bg="#F5F5F5").pack()
    
    # GST (5%) Breakdown
    gst = round(grand_total * 0.05, 2)
    payable_amount = grand_total + gst
    
    summary_frame = tk.Frame(bill_window, bg="#F5F5F5")
    summary_frame.pack(fill="x", padx=20, pady=5)
    
    tk.Label(summary_frame, text=f"Subtotal:  Rs.{grand_total}\nCGST+SGST (5%): Rs.{gst}\nTotal Payable: Rs.{payable_amount}", 
             font=("Courier", 11, "bold"), justify=tk.RIGHT, bg="#F5F5F5").pack(side=tk.RIGHT)
             
    tk.Label(bill_window, text="Thank You for Ordering! 🎉\nVisit Again!", font=("Arial", 12, "italic"), fg="gray", bg="#F5F5F5").pack(side=tk.BOTTOM, pady=20)
#root.mainloop se window screen pr ruki rhegi agr yeh nhi hoga toh window open hote hi close ho jayegi
root.mainloop()