from sqlalchemy import Column,Integer,String,Date,ForeignKey

from app.services.database import Base
from sqlalchemy.orm import relationship
class Subscription(Base):
    __tablename__="subscription"
    id = Column(Integer, primary_key=True,index=True)
    member_id = Column(Integer, ForeignKey("members.id"))
    plan_id = Column(Integer, ForeignKey("plans.id"))
    start_date = Column(Date)
    end_date = Column(Date)
    gym_id = Column(Integer, ForeignKey("gyms.id"))
    
    plan = relationship("Plan")






    










    




    