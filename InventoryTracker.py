class InventoryTracker:
    def __init__(self):
        self.inventory = {}

    def addItem(self, item_name, quantity):
        self.inventory[item_name] = self.inventory.get(item_name, 0) + quantity

    def removeItem(self, item_name, quantity):
        if item_name in self.inventory:
            self.inventory[item_name] = max(0, self.inventory[item_name] - quantity)

    def checkStockLevel(self, item_name):
        return self.inventory.get(item_name, 0)
    
    def alertLowStock(self, item_name, threshold=5):
        level = self.checkStockLevel(item_name)
        if level < threshold:
            print(f"Low stock alert: {item_name} has only {level} units left")
        return level < threshold