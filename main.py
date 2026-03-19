import fear_and_greed

index = fear_and_greed.get()
print(f"Current Fear and Greed Index\n{index.description}\n{round(index.value)}")