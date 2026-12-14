from pydantic import BaseModel,ConfigDict,Field
class PredictionRequest(BaseModel):
 model_config=ConfigDict(str_strip_whitespace=True,extra="forbid")
 location:str=Field(min_length=1,max_length=120)
 total_sqft:float=Field(gt=100,le=100000)
 bath:int=Field(ge=1,le=30)
 bhk:int=Field(ge=1,le=30)
class PredictionResponse(BaseModel):
 location:str;total_sqft:float;bath:int;bhk:int
 predicted_price_lakhs:float;predicted_price_inr:float;predicted_price_crores:float
 currency:str="INR";price_unit:str="Indian lakh";model_name:str;model_version:str;request_id:str;model_note:str
