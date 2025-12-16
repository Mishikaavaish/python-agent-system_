# cafe chatbot using transformers
# simple chatbot for taking orders

from transformers import pipeline
import re
menu = {
    'coffee': ['espresso', 'latte', 'cappuccino', 'americano'],
    'tea': ['green tea', 'black tea', 'chai'],
    'food': ['sandwich', 'croissant', 'muffin', 'bagel'],
    'sizes': ['small', 'medium', 'large']
}
prices = {
    'espresso': 3.5,
    'latte': 4.5,
    'cappuccino': 4.5,
    'americano': 3.5,
    'green tea': 3.0,
    'black tea': 3.0,
    'chai': 3.5,
    'sandwich': 6.0,
    'croissant': 3.5,
    'muffin': 3.0,
    'bagel': 3.5
}
class CafeChatbot:
    def __init__(self):
        self.order = []
        self.total = 0
        print("loading chatbot model...")
        try:
            self.nlp = pipeline("sentiment-analysis")
            self.model_loaded = True
        except:
            print("couldn't load model, using basic mode")
            self.model_loaded = False
    
    def greet(self):
        print("\nHi! Welcome to our cafe!")
        print("What can I get for you today?")
        print("\nOur menu:")
        print("Coffee: espresso, latte, cappuccino, americano")
        print("Tea: green tea, black tea, chai")
        print("Food: sandwich, croissant, muffin, bagel")
        print("\nType 'done' when finished ordering")
        print("Type 'menu' to see menu again")
        print("Type 'order' to see your current order\n")
    
    def find_items(self, text):
        text = text.lower()
        found = []
        
        for item in prices.keys():
            if item in text:
                found.append(item)
        
        return found
    
    def add_to_order(self, item):
        self.order.append(item)
        self.total += prices[item]
        print(f"Added {item} to your order! (${prices[item]})")
    
    def show_order(self):
        if not self.order:
            print("Your order is empty")
            return
        
        print("\nYour current order:")
        for i, item in enumerate(self.order, 1):
            print(f"{i}. {item} - ${prices[item]}")
        print(f"Total: ${self.total:.2f}\n")
    
    def process_input(self, user_input):
        text = user_input.lower().strip()
        
        if text == 'done':
            return 'done'
        
        if text == 'menu':
            self.greet()
            return 'continue'
        
        if text == 'order':
            self.show_order()
            return 'continue'
    
        items = self.find_items(text)
        
        if items:
            for item in items:
                self.add_to_order(item)
        else:
            print("Sorry, I didn't find that item. Can you try again?")
        
        return 'continue'
    
    def checkout(self):
        if not self.order:
            print("No items in order!")
            return
        
        print("\n" + "="*40)
        print("FINAL ORDER")
        print("="*40)
        self.show_order()
        print("Thanks for your order!")
        print("Your order will be ready soon!")
    
    def run(self):
        self.greet()
        
        while True:
            user_input = input("You: ")
            
            if not user_input.strip():
                continue
            
            result = self.process_input(user_input)
            
            if result == 'done':
                self.checkout()
                break
            
                                                             # asking want more
            if self.order:
                print("Anything else?")
                
class SimpleChatbot:
    def __init__(self):
        self.order = []
        self.total = 0
    
    def greet(self):
        print("\nWelcome to Cafe Bot!")
        print("="*40)
        print("\nMENU:")
        print("-"*40)
        print("COFFEE: espresso ($3.5), latte ($4.5),")
        print("        cappuccino ($4.5), americano ($3.5)")
        print("TEA: green tea ($3), black tea ($3), chai ($3.5)")
        print("FOOD: sandwich ($6), croissant ($3.5),")
        print("      muffin ($3), bagel ($3.5)")
        print("-"*40)
        print("\nCommands: 'done', 'menu', 'order'\n")
    
    def find_items(self, text):
        text = text.lower()
        found = []
        for item in prices.keys():
            if item in text:
                found.append(item)
        return found
    
    def process(self, text):
        text = text.lower()
        
        if 'done' in text or 'finish' in text or 'checkout' in text:
            return 'done'
        
        if 'menu' in text:
            self.greet()
            return 'continue'
        
        if 'order' in text and 'my' in text:
            self.show_order()
            return 'continue'
        
        items = self.find_items(text)
        if items:
            for item in items:
                self.order.append(item)
                self.total += prices[item]
                print(f"Got it! Added {item} (${prices[item]})")
        else:
            print("Hmm, I didn't catch that. Try again?")
        
        return 'continue'
    
    def show_order(self):
        if not self.order:
            print("Your order is empty!")
            return
        
        print("\nCurrent order:")
        for item in self.order:
            print(f"  - {item} (${prices[item]})")
        print(f"Total: ${self.total:.2f}\n")
    
    def run(self):
        self.greet()
        while True:
            msg = input("You: ")
            if not msg.strip():
                continue
            result = self.process(msg)
            if result == 'done':
                print("\n" + "="*40)
                print("YOUR ORDER")
                print("="*40)
                self.show_order()
                print("Thanks! Your order is being prepared!")
                print("="*40)
                break
                                           # running chatbot
if __name__ == "__main__":
    print("Starting cafe chatbot...")
    
    try:
        bot = CafeChatbot()
        bot.run()
    except Exception as e:
        print(f"Error with transformer model: {e}")
        print("Using simple version instead...\n")
        bot = SimpleChatbot()
        bot.run()