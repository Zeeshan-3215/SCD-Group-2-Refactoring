from TripDAO import TripDAO
from UserSession import UserSession
from UserNotLoggedInException import UserNotLoggedInException


class TripService:

    def get_trips_by_user(self, user):
        logged_user = UserSession.get_instance().get_logged_user()
        if not logged_user:
            raise UserNotLoggedInException()
        if not self._is_friend_of(user, logged_user):
            return []
        return TripDAO.find_trips_by_user(user)

    def _is_friend_of(self, user, other):
        is_friend = False
        for friend in user.getFriends():
            if friend == other:
                is_friend = True
                break
        return is_friend