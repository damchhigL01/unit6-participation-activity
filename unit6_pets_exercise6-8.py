"""
Program: Pet dictionary list program
Author: Damchhig Lama
Purpose: To store pet details in dictionaries and print each pet's animal and owner using a loop.
Date: 02/17/2026
"""

pet1 = {"animal": "dog", "owner": "Sam"}
pet2 = {"animal": "cat", "owner": "Mia"}
pet3 = {"animal": "fish", "owner": "Alex"}
pet4 = {"animal": "bird", "owner": "Lily"}

pets = [pet1, pet2, pet3, pet4]

for pet in pets:
    print("Animal:", pet["animal"])
    print("Owner:", pet["owner"])
    print()
