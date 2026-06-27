from flask import Flask, render_template, request, redirect
import dados


app = Flask(__name__)



@app.route("/")
def index():

    livros = dados.carregar_do_arquivo()

    return render_template(
        "index.html",
        livros=livros
    )




@app.route('/atualizar', methods=['GET','POST'])
def atualizar():


    isbn = request.args.get('isbn')


    livros = dados.carregar_do_arquivo()


    livro = None


    for l in livros:

        if l['isbn'] == isbn:

            livro = l



    if request.method == 'POST':


        livro['titulo'] = request.form['titulo']

        livro['autor'] = request.form['autor']



        dados.salvar_no_arquivo(livros)



        return redirect('/')



    return render_template(
        'atualizar.html',
        livro=livro
    )






@app.route('/deletar', methods=['POST'])
def deletar():


    isbn = request.form['isbn']


    livros = dados.carregar_do_arquivo()



    for livro in livros:


        if livro['isbn'] == isbn:


            livros.remove(livro)

            break




    dados.salvar_no_arquivo(livros)



    return redirect('/')






if __name__ == "__main__":

    app.run(debug=True)