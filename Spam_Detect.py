import pandas as pd
import re

class KeywordSpamDetector:
    #Use Regular Expressions to find keywords that indicate spam messages with their weights,
    #Define a threshold variable that will indicate if a message is a spam using their weights.
    def __init__(self, threshold=2):
        self.threshold = threshold
        self.spam_patterns = [
            (r'\bR\b', 1.7),  # Single R for money mention
            (r'\bR\bR\bR\b', 2.8),
            (r'\bearn\s+R\b|\bmake\s+money\b', 2.5),
            (r'\bR\d+[,.]?\d*\b', 2.5), # Matches R100, R1,000, R5.99
            (r'\bincome\s+from\s+home\b|\bwork\s+from\s+home\b', 2.5),
            (r'\bfinancial\s+freedom\b', 2.2),
            (r'\bdouble\s+your\s+income\b|\bdouble\s+your\s+money\b', 2.7),
            (r'\brisk-free\b|\bno\s+risk\b', 1.8),
            (r'\bdebt\s+consolidation\b|\bget\s+out\s+of\s+debt\b', 2.4),
            (r'\bcash\s+bonus\b|\bextra\s+cash\b', 2.2),
            (r'\bunlimited\s+earnings\b', 2.7),
            (r'\bget\s+paid\b', 2.1),

            # Urgency & Scarcity
            (r'\bact\s+now\b', 2.7),
            (r'\boffer\s+expires\b|\blimited\s+time\b', 2.5),
            (r'\burgent\b|\bimmediate\s+response\b', 2.6),
            (r'\bimportant\s+notification\b', 2.4),
            (r'\bfinal\s+notice\b', 2.8),
            (r'\blast\s+chance\b', 2.4),

            # Prizes, Freebies, & "Too Good to Be True"
            (r'\bfree\b', 2.0),
            (r'\bwin\b|\bwinner\b|\bwinning\b|\bwon\b', 2.5),
            (r'\bselected\b', 2.2),
            (r'\bcongratulations\b', 2.1),
            (r'\bprize\b|\breward\b', 2.5),
            (r'\bclaim\s+your\s+prize\b', 2.8),
            (r'\bfree\s+gift\b|\bfree\s+membership\b', 2.3),
            (r'\bno\s+strings\s+attached\b|\bno\s+catch\b', 2.0),
            (r'\bguaranteed\b', 2.1),

            # Phishing & Security Scams
            (r'\bverify\s+your\s+account\b', 2.7),
            (r'\bsecurity\s+alert\b', 2.6),
            (r'\bupdate\s+your\s+information\b', 2.5),
            (r'\bconfirm\s+your\s+identity\b', 2.6),
            (r'\bsuspended\b', 2.4),
            (r'\birs\b', 2.9),
            (r'\bsocial\s+security\b', 2.9),
            (r'\bfbi\b', 2.8),
            (r'\bclick\s+below\b|\bclick\s+here\b', 2.3),

            # Adult Content, Pharmaceuticals, & Replicas
            (r'\bviagra\b|\bcialis\b', 3.0),
            (r'\bonline\s+pharmacy\b', 2.7),
            (r'\brolex\b|\breplica\b', 2.8),
            (r'\badult\b', 2.9),
            (r'\bwebcam\b', 2.8),

            # Loans & Credit Offers
            (r'\bloan\b', 2.3),
            (r'\bpre-approved\b', 2.4),
            (r'\bno\s+credit\s+check\b', 2.6),
            (r'\bapply\s+now\b', 2.3),
            (r'\bpayday\s+loan\b', 2.7),

            # Other Common Spam Triggers
            (r'\bcall\s+now\b', 2.4),
            (r'\btext\s+stop\b', 2.0),
            (r'\bweight\s+loss\b|\blose\s+weight\b', 2.3),
            (r'\bburn\s+fat\b|\blose\s+pounds\b', 2.2),
            (r'\bmiracle\s+cure\b', 2.5),
            (r'\bcasino\b', 2.8),
            (r'\bdiet\s+pill\b', 2.4),
        ]

    def calculate_spam_score(self, text):
        #Calculate a weighted spam score for the text
        text = str(text).lower()
        total_score = 0
        
        for pattern, weight in self.spam_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                total_score += weight * len(matches)
                
        return total_score

    def is_spam(self, text):
        """Determine if text is spam based on score threshold"""
        return self.calculate_spam_score(text) >= self.threshold
    
    def explain_decision(self, text):
        """Provide explanation for why text was classified as spam or not"""
        text = str(text)
        explanation = []
        score = 0
        
        for pattern, weight in self.spam_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            if matches:
                pattern_score = weight * len(matches)
                score += pattern_score
        
        explanation.append(f"Total score: {score} (threshold: {self.threshold})")
        return explanation, score >= self.threshold

  
detector = KeywordSpamDetector(threshold=3)
alternative = KeywordSpamDetector() 

#read excel file and returns pandas format messages for SMS and Email
def excel_file(fileName):
    Excel_message = pd.read_excel(fileName)
    sms_df = Excel_message[Excel_message["Channel"] == "SMS"].reset_index(drop=True)
    email_df = Excel_message[Excel_message["Channel"] == "Email"].reset_index(drop=True)
    return sms_df, email_df

#Gives Results of the Spam detection and clasifies a message whether it is a spam or not
def output(message_list):
    print("\n\tSpam Messages\t\n")
    for msg in message_list:
        explanation, is_spam = detector.explain_decision(msg)
        if(is_spam==True):
            print(f"Message: {msg}")
            print(f"Spam: {is_spam}")
            for line in explanation:
                print(f"  {line}")
            print("-" * 50)

    print("\n\tNon-Spam Messages\t\n")
    for msg in message_list:
        explanation, is_spam = detector.explain_decision(msg)
        if(is_spam==False):
            print(f"Message: {msg}")
            print(f"Spam: {is_spam}")
            for line in explanation:
                print(f"  {line}")
            print("-" * 50)
    return None

#For Excel
sms_mess, email_mess = excel_file("messages_dataset.xlsx")
Excel_SMSmessage_list = sms_mess["Content"].tolist()
Excel_Emailmessage_list = email_mess["Content"].tolist()

print("For SMS MESSAGES: ")
output(Excel_SMSmessage_list)

print("For Email MESSAGES: ")
output(Excel_Emailmessage_list)

    