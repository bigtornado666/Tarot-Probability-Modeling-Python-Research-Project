import random

#1. Build the dictionary of the probablity of each tarot cards.

tarot_cards_dic = {'The Fool':0.5, 'The Magician':0.5, 'The High Priestess':0.2, 'The Empress':0.9, 'The Emperor':1, 'The Hierophant':0.67, 'The Lover':0.5, 'The Chariot':0.2, 'Strength':0.8, 'The Hermit':0, 'Wheel of Fortune':1, 'Justice':0.5, 'The Hanged Man':0, 'Death':0, 'Temperance':0.5, 'The Devil':0, 'The Tower':0, 'The Star':0.7,'The Moon':0.33, 'The Sun':1, 'Judgment':1, 'The World':1, 
            'Ace of Swords':0.5, 'Two of Swords':0, 'Three of Swords':0, 'Four of Swords':0, 'Five of Swords':0.25, 'Six of Swords':0.5, 'Seven of Swords':0.7, 'Eight of Swords':0, 'Nine of Swords':0, 'Ten of Swords':0, 'Page of Swords':0.5, 'Knight of Swords':0.75, 'Queen of Swords':0.5, 'King of Swords':0.5, 
            'Ace of Wands':0.75, 'Two of Wands':0.5, 'Three of Wands':0.6, 'Four of Wands':0.6, 'Five of Wands':0.5, 'Six of Wands':1, 'Seven of Wands':0.7, 'Eight of Wands':1,'Nine of Wands':0, 'Ten of Wands':0, 'Page of Wands':0.5, 'Knight of Wands':1, 'Queen of Wands':0.75, 'King of Wands':0.75, 
            'Ace of Cups':0.75, 'Two of Cups':0.5, 'Three of Cups':1, 'Four of Cups':0.25, 'Five of Cups':0, 'Six of Cups':0.5, 'Seven of Cups':0.25, 'Eight of Cups':0, 'Nine of Cups':1, 'Ten of Cups':0.75, 'Page of Cups':0.75, 'Knight of Cups':0.75, 'Queen of Cups':0.25, 'King of Cups':0.25, 
            'Ace of Pentacles':0.75, 'Two of Pentacles':0.5, 'Three of Pentacles':0.7, 'Four of Pentacles':1, 'Five of Pentacles':0, 'Six of Pentacles':0.5, 'Seven of Pentacles':0.7, 'Eight of Pentacles':0.8, 'Nine of Pentacles':0.9, 'Ten of Pentacles':1, 'Page of Pentacles':0.25, 'Knight of Pentacles':0.25, 'Queen of Pentacles':0.75, 'King of Pentacles':0.75}

tarot_cards_list = list(tarot_cards_dic.items())

#2. Ask question no.1: What's the winning percentage of Croatia? (Ground truth: 0.461)

print("What's the winning percentage of Croatia (vs Japan)?")

#3. Draw a card from the deck for 10,000 times.

new_list=[]
for i in range(10000):
    card = random.choice(tarot_cards_list)
    new_list.append(card)

print(new_list)

#4. See which card appears the most

count=0
temp=0
index=0
for x in range (0,len(new_list)):
  temp=new_list.count(new_list[x])

  if (temp>count):
    count=temp
    index=x
mostFrequentCard=new_list[index]

print("The most frequent card is: ", str(mostFrequentCard[0]))
print("The card appeared ", count, "times in total.")
print("The prediction of winning probability is ", str(mostFrequentCard[1]))
