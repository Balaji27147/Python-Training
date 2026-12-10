user_a="kiran"
useer_b="vikram"
friends_a={"vikram","sneha","rahul","pooja"}
friends_b={"kiran","sneha","pooja","nikhil","arjun"}
print("Mutal Friends:",friends_a&friends_b)
sug = friends_b - friends_a
sug.discard(user_a)
print("Suggestions for",sug)