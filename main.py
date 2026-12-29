u1 = str(input("Censor or Exit: ")).lower()

while u1 != "exit":
    if u1 == "censor":
        u = str(input("Enter a message to censor: ").lower())
        c1 = "damn"
        c2 = "hell"
        c3 = "crap"
        c4 = "suck"
        c5 = "idiot"
        c6 = "stupid"
        c7 = "dumbass"
        c8 = "jerk"
        c9 = "moron"
        c10 = "loser"
        c11 = "fuck"
        c12 = "fucking"
        c13 = "fucker"
        c14 = "motherfucker"
        c15 = "shit"
        c16 = "bullshit"
        c17 = "asshole"
        c18 = "bastard"
        c19 = "bitch"
        c20 = "son of a bitch"
        c21 = "piss"
        c22 = "dick"
        c23 = "pussy"
        c24 = "cock"
        c25 = "dickhead"
        c26 = "cunt"
        c27 = "slut"
        c28 = "whore"
        c28 = "whore"
        c29 = "horny"
        c30 = "handjob"
        c31 = "blowjob"
        c32 = "orgasm"
        c33 = "masturbate"
        c34 = "chutiya"
        c35 = "madarchod"
        c36 = "behenchod"
        c37 = "bhosdike"
        c38 = "bhosdiwala"
        c39 = "gaand"
        c40 = "gandu"
        c41 = "harami"
        c42 = "randi"
        c43 = "lund"
        c44 = "lauda"
        c45 = "lavde"
        c46 = "go to hell"
        c47 = "fuck off"
        c48 = "shut the fuck up"
        c49 = "piece of shit"
        c50 = "what the hell"
        c51 = "screw you"

        if ((c1 in u) or (c2 in u) or (c3 in u) or (c4 in u) or (c5 in u) or (c6 in u) or (c7 in u) or (c8 in u) or (c9 in u) or (c10 in u) or (c11 in u) or (c12 in u) or (c13 in u) or (c14 in u) or (c15 in u) or (c16 in u) or (c17 in u) or (c18 in u) or (c19 in u) or (c20 in u) or (c21 in u) or (c22 in u) or (c23 in u) or (c24 in u) or (c25 in u) or (c26 in u) or (c27 in u) or (c28 in u) or (c29 in u) or (c30 in u) or (c31 in u) or (c32 in u) or (c33 in u) or (c34 in u) or (c35 in u) or (c36 in u) or (c37 in u) or (c38 in	u)):
            r = u.replace(c1, "****").replace(c2, "****").replace(c3, "****").replace(c4, "****").replace(c5, "****").replace(c6, "****").replace(c7, "****").replace(c8, "****").replace(c9, "****").replace(c10, "****").replace(c11, "****").replace(c12, "****").replace(c13, "****").replace(c14, "****").replace(c15, "****").replace(c16, "****").replace(c17, "****").replace(c18, "****").replace(c19, "****").replace(c20, "****").replace(c21, "****").replace(c22, "****").replace(c23, "****").replace(c24, "****").replace(c25, "****").replace(c26, "****").replace(c27, "****").replace(c28, "****").replace(c29, "****").replace(c30, "****").replace(c31, "****").replace(c32, "****").replace(c33, "****").replace(c34, "*****").replace(c35, "**********").replace(c36, "**********").replace(c37, "**********").replace(c38, "**********").replace(c39, "****").replace(c40, "*****").replace(c41, "******").replace(c42, "*****").replace(c43, "****").replace(c44, "*****").replace(c45, "*****").replace(c46, "***********").replace(c47, "*********").replace(c48, "*****************").replace(c49, "*****************").replace(c50, "*****************").replace(c51, "***********")
            print(r)
        else:
            print("Message is clean.")
            u1 = str(input("Censor or Exit: ")).lower()
            if u1 == "exit" :
                    print("Exiting the program.")
                    exit()
else:
    print("Exiting the program.")
