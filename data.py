from helpers import get_constant_courier_data


COURIER_LOGIN_DATA = get_constant_courier_data()

SUCCESSFUL_CREATION_REQUEST_BODY = '{"ok":true}'
CREATION_REQUEST_WITHOUT_ANY_PARAMS_BODY = 'Недостаточно данных для создания учетной записи'
CREATION_REQUEST_WITH_EXISTING_LOGIN_BODY = 'Этот логин уже используется'
LOGIN_WITH_WRONG_LOGIN_OR_PASSWORD = 'Учетная запись не найдена'
LOGIN_WITHOUT_LOGIN_OR_PASSWORD = 'Недостаточно данных для входа'
LOGIN_WITH_UNEXISTING_LOGIN_AND_PASSWORD = 'Учетная запись не найдена'

LIST_FOR_ANY_EMPTY_PARAM_PARAMETRIZE = [
    (COURIER_LOGIN_DATA['login_pass'].get('login'), ''),
    ('', COURIER_LOGIN_DATA['login_pass'].get('password'))
]
