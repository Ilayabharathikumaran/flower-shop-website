from flask import Flask, render_template, request,send_file
import pandas

main=Flask(__name__)

rafire=[['devil_1.jpg',"DEATHLY FLOWER","$100","The flower is created from the death essence of the demons who born from the hatred of war."],
		['devil_2.jpg',"DEATHLY FLOWER","$100","The flower is created from the death essence of the demons who born from the hatred of war."],
		['devil_3.jpg',"DEATHLY FLOWER","$100","The flower is created from the death essence of the demons who born from the hatred of war."],
		['devil_4.jpeg',"DEATHLY FLOWER","$100","The flower is created from the death essence of the demons who born from the hatred of war."],
		['devil_5.jpeg',"DEATHLY FLOWER","$100","The flower is created from the death essence of the demons who born from the hatred of war."],
		['devil_6.jpg',"DEATHLY FLOWER","$100","The flower is created from the death essence of the demons who born from the hatred of war."],
		]

@main.route("/submit",methods=['POST','GET'])
def submit():
	data = request.form
	frame={'name': [], 'phone': [], 'email': [], 
		   'date': [], 'time': [], 'area': [], 
		   'city': [], 'state': [], 'post-code': []} 
	
	for i in data.keys():
		try:
			frame[i]+=[float(data[i])]
		except:
			frame[i]+=[data[i]]
	try:
		pandas.concat([pandas.read_csv('submit.csv'),pandas.DataFrame(frame)]).to_csv('submit.csv', index = False)
	except:
		pandas.DataFrame(frame).to_csv('submit.csv', index = False)

	return render_template("buy.html", sub=True)

@main.route("/buy",methods=['POST','GET'])
def buy():
    return render_template("buy.html", sub=False)

@main.route("/chart",methods=['POST','GET'])
def chart():
    return render_template("chart.html")

@main.route("/",methods=['POST','GET'])
def main_div():
    return render_template("index.html", rafire=rafire)

if __name__ == '__main__':
    main.run(debug=True)