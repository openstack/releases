#    Licensed under the Apache License, Version 2.0 (the "License"); you may
#    not use this file except in compliance with the License. You may obtain
#    a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
#    WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
#    License for the specific language governing permissions and limitations
#    under the License.

from openstack_releases import series_sorting
from openstack_releases import series_status


def eom():
    series = series_status.SeriesStatus.default()
    for current_series in sorted(series, key=series_sorting.keyfunc):
        if series.get(current_series).is_eom:
            print(current_series)


def inbetween_eol():
    series = series_status.SeriesStatus.default()
    found_1st_unmaintained_series = False
    for current_series in sorted(series, key=series_sorting.keyfunc):
        if series.get(current_series).is_eom:
            found_1st_unmaintained_series = True
        elif found_1st_unmaintained_series and not series.get(current_series).is_maintained:
            print(current_series)


def maintained():
    series = series_status.SeriesStatus.default()
    for current_series in series:
        if series.get(current_series).is_maintained:
            if current_series != 'independent':
                print(current_series)
