from collections import Counter
#Listorna "importeras" nu genom att man skriver sina adresser i terminalen. En lista
#av adresser sepererade med ',' (inga extra mellanslag.)

total_import = 0
uniqe_emails = set()

while True:
    import_list = input("Lägg in e-postadresser, separera med ',': ").lower().split(",")
    total_import += len(import_list)
    uniqe_emails.update(import_list)

    if input("Lägga till fler ja/nej ") == "ja":
        continue
    else:
        break

domains = [email.split("@")[1] for email in uniqe_emails]
domains_counter = Counter(domains).most_common(3)

print("Topp 3 av mest förekommande domäner")
for i, (domain, count) in enumerate(domains_counter, start = 1):
    print(f"{i}. {domain} - {count}st")

print()
print(f"Totalt antal importerade mailadresser: {total_import}")
print(f"Totalt antal unika mailadresser: {len(uniqe_emails)}")