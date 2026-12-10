import sys

from ytdl_sub.cli.parsers.main import parser
from ytdl_sub.utils.logger import Logger, LoggerLevels


def _main() -> int:
    # Set log level before any other ytdl-sub files are imported. That way, when loggers
    # get initialized, they will see the set log level
    args, _ = parser.parse_known_args()
    Logger.set_log_level(log_level_name=args.ytdl_sub_log_level)

    # Suppress all logs during inspection since the output of the subcommand itself
    # is all that is necessary
    if args.subparser == "inspect":
        Logger.set_log_level(log_level_name=LoggerLevels.QUIET.name)

    # pylint: disable=import-outside-toplevel
    import ytdl_sub.cli.entrypoint

    # pylint: enable=import-outside-toplevel

    subs = ytdl_sub.cli.entrypoint.main()
    if any(sub.exception for sub in subs):
        return 1  # Return error-code if any exceptions occurred
    return 0


def main():
    """
    Entrypoint for ytdl-sub
    """
    try:
        # Output UTF-8 like the default in Python 3.15. Some platform default encodings can't
        # represent all characters, for example, the ANSI code page on Windows when output goes
        # to a file or a pipe
        sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape")
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")

        return_code = _main()
        Logger.cleanup(has_error=return_code != 0)
        sys.exit(return_code)
    except Exception as exc:  # pylint: disable=broad-except
        Logger.log_exception(exception=exc)
        sys.exit(1)


if __name__ == "__main__":
    main()
