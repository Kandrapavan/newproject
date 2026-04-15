def person(name,**kwlargs):
    print("name:",name)
    for k,v in kwlargs.items():
        print(k,":",v)
person(name="pavan",age="24",loc="hyd",tech="python")