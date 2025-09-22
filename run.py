from app import create_app

# buat instance app dari factory
app = create_app()

if __name__ == "__main__":
    # debug=True biar otomatis reload & kelihatan error detail
    app.run(debug=True)
