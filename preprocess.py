import nltk

nltk.download('stopwords') #Stop words in english
nltk.download('wordnet') #Vocabulary for lemmatization
nltk.download('punkt') #Tokenizer Rules
nltk.download('punkt_tab')

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import re


def process_review(review):
    #convert the review into lower case
    review_lower = review.lower()
    
    #Remove punctuations, numbers and convert contraction into normal form
    text=re.sub(r"n't\b"," not",review_lower) #doesn't -> does not
    text=re.sub(r"[^a-z\s]","",text) #keep letter and space
    text=re.sub(r"\s+"," ",text).strip() #replace excessive space with single white space

    #tokenize the review: convert sentences into words
    words=word_tokenize(text)

    #Remove stop words
    stop_words=set(stopwords.words("english"))-{"not","no","nor"}
    stop_words_removed =[word for word in words if word not in stop_words]

    #Lemmatization
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(token,pos='n') for token in stop_words_removed]

    #put together left over words
    return" ".join(lemmatized_tokens)


print(process_review('The product works very well!!!'))