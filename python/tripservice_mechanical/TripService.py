from TripDAO import TripDAO
from UserSession import UserSession
from UserNotLoggedInException import UserNotLoggedInException


class TripService:

    def get_trips_by_user(self, user):
      logged_user = UserSession.get_instance().get_logged_user()
      if not logged_user:
        raise UserNotLoggedInException()
      if not user.is_friend_with(logged_user):
        return []
      return TripDAO.find_trips_by_user(user)