def schedule_update_checks(interval):
    """
    Initialises and starts the advanced Python scheduler
    """
    try:
        from apscheduler.scheduler import Scheduler
    except ImportError:
        return
    else:
        sched = Scheduler()

        @sched.interval_schedule(seconds=86400)
        def __check():
            """
            Periodically checks for updates
            """
            try:
                from django.core import management
                management.call_command('checkupdates', verbosity=0, interactive=False)
            except Exception as e:
                print(e)

        sched.start()
