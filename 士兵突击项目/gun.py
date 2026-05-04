class Gun:
    def __init__(self,gun_type,bullets_num=0):
        self.gun_type= gun_type
        self.bullets_num= bullets_num
        
    def add_bullets(self,bullets_num):
        self.bullets_num+=bullets_num
        print(f'Added {bullets_num} bullets, now you have {self.bullets_num} bullets.')


    def shoot(self):
        if self.bullets_num<=0:
            print('shoot failed')
            return False
        self.bullets_num-=1
        print('shoot successfully')
        return True

if __name__ =="__main__":
    ak47 = Gun('AK47')
    ak47.shoot()
    ak47.add_bullets(10)
    ak47.shoot()
    

        
