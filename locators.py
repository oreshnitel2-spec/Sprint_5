
PERSONAL_CABINET = "//a[@href='/account']" #- кнопка "Личный кабинет"
REGISTER_BUTTON = "//a[@href='/register']" #- кнопка "Зарегистрироваться" на странице входа
NAME_INPUT = "(//input[@name='name'])" # - поле "Имя" на странице регистрации
EMAIL_INPUT = "(//input[@name='name'])[2]" # - поле "E-mail" на странице регистрации
PASSWORD_INPUT = "//input[@name='Пароль']" # - поле "Пароль" на странице регистрации
REGISTER_SUBMIT_BUTTON = "//button[text()='Зарегистрироваться']" # - кнопка "Зарегистрироваться" на странице регистрации
LOGIN_TITLE = "//h2[text()='Вход']" # - заголовок "Вход" на странице входа
INCORRECT_PASSWORD_ERROR = "//p[text()='Некорректный пароль']" # - сообщение "Некорректный пароль" при вводе некорректного пароля на странице регистрации

MAIN_LOGIN_BUTTON = "//button[text()='Войти в аккаунт']" #- кнопка "Войти в аккаунт" на главной странице
EMAIL_INPUT_LOGIN = "(//input[@name='name'])" # - поле "E-mail" на странице входа
PASSWORD_INPUT_LOGIN = "//input[@name='Пароль']" # - поле "Пароль" на странице входа
LOGIN_SUBMIT_BUTTON = "//button[text()='Войти']" # - кнопка "Войти" на странице входа
ORDER_SUBMIT_BUTTON = "//button[text()='Оформить заказ']" # - кнопка "Оформить заказ" на главной странице
LOGIN_PAGE_BUTTON = "//a[@href='/login']" # - кнопка "Войти" на странице регистрации 
FORGOT_PASSWORD_BUTTON = "//a[@href='/forgot-password']" # - кнопка "Забыли пароль?" на странице входа
LOGIN_BUTTON_RESET_PASSWORD = "//a[@href='/login']" # - кнопка "Войти" на странице сброса пароля

PROFILE_BUTTON = "//a[@href='/account/profile']" # - кнопка "Профиль" в личном кабинете
CONSTRUCTOR_BUTTON = "//p[text()='Конструктор']" # - кнопка "Конструктор" в шапке сайта
LOGO_BUTTON = "//a[@href='/']" # - логотип сайта в шапке
LOGOUT_BUTTON = "//button[text()='Выход']" # - кнопка "Выход" в личном кабинете

SOUSES_BUTTON = "//span[text()='Соусы']" # - кнопка "Соусы" в конструкторе
BUNS_BUTTON = "//span[text()='Булки']" # - кнопка "Булки" в конструкторе
BUNS_TITLE = "//h2[text()='Булки']" # - заголовок "Булки" в конструкторе