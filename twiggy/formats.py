import copy

from .lib.converter import ConversionTable, Converter
from .lib import iso8601time

#: a default line-oriented converter
line_conversion = ConversionTable([
    Converter(key='time',
              # ISO 8601 - it sucks less!
              convertValue=iso8601time,
              convertItem='{1}'.format,
              required=True),
    ('level', str, '{1}'.format, True),
    ('name', str, '{1}'.format),
])

line_conversion.genericValue = str
line_conversion.genericItem = "{0}={1}".format
line_conversion.aggregate = ':'.join

class LineFormat(object):
    """format a message for text-oriented output. Returns a string."""

    def __init__(self, separator=':', traceback_prefix='\nTRACE ',
        conversion=line_conversion):
        """TODO: Implement this function"""
        self.separator = separator
        self.traceback_prefix = traceback_prefix
        self.conversion = conversion

    def __copy__(self):
        """TODO: Implement this function"""
        new_format = LineFormat(
            separator=self.separator,
            traceback_prefix=self.traceback_prefix,
            conversion=copy.copy(self.conversion)
        )
        return new_format

    def __call__(self, msg):
        """TODO: Implement this function"""
        parts = []
        
        # Add formatted fields
        fields_str = self.format_fields(msg)
        if fields_str:
            parts.append(fields_str)
        
        # Add formatted text
        text_str = self.format_text(msg)
        if text_str:
            parts.append(text_str)
        
        result = self.separator.join(parts)
        
        # Add formatted traceback
        traceback_str = self.format_traceback(msg)
        if traceback_str:
            result += traceback_str
            
        return result

    def format_text(self, msg):
        """format the text part of a message"""
        """TODO: Implement this function"""
        if hasattr(msg, 'text') and msg.text:
            return str(msg.text)
        return ''

    def format_traceback(self, msg):
        """format the traceback part of a message"""
        """TODO: Implement this function"""
        if hasattr(msg, 'traceback') and msg.traceback:
            return self.traceback_prefix + str(msg.traceback)
        return ''

    def format_fields(self, msg):
        """format the fields of a message"""
        """TODO: Implement this function"""
        if hasattr(msg, '__dict__'):
            fields = {}
            for key, value in msg.__dict__.items():
                if key not in ('text', 'traceback') and value is not None:
                    fields[key] = value
            return self.conversion.convert(fields)
        return ''

## some useful default objects

#: a decent-looking format for line-oriented output
line_format = LineFormat(conversion=line_conversion)

#: a format for use in the shell - no timestamp
shell_format = copy.copy(line_format)
shell_format.conversion.get('time').convertItem = lambda k, v: None
