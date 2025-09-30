class Prasun_Linear_Regression:
    def __init__(self):
        self.m = None
        self.b = None
        
    def fit(self , X_train, y_train):
        numerator = 0
        denominator = 0
        
        for i in range(X_train.shape[0]):
            numerator = numerator + ((X_train[i]-X_train.mean()) * (y_train[i]-y_train.mean()))
            denominator = denominator + ((X_train[i]-X_train.mean()) ** 2)
            
        self.m = numerator/denominator
        self.b = y_train.mean() - (self.m * X_train.mean())
        print(f"The value of weightage or m is: {self.m}")
        print(f"The value of offset or b is: {self.b}")
        
    def predict(self, X_test):
        
        print(self.m * X_test + self.b) 
        
