from TripDAO import TripDAO
from UserSession import UserSession
from UserNotLoggedInException import UserNotLoggedInException

class TripService:
  def get_trips_by_user(self, user):
    logged_user = UserSession.get_instance().get_logged_user()
    if not logged_user:
        raise UserNotLoggedInException()
    is_friend = False
    for friend in user.getFriends():
        if friend == logged_user:
            is_friend = True
            break
    if not is_friend:
      return []
    return TripDAO.find_trips_by_user(user)


